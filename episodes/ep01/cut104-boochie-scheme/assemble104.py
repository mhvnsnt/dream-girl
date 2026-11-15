#!/usr/bin/env python3
"""CUT 104 assembly — 528f / 22.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 103 v4 — render each UNIQUE drawing ONCE to a
1920x1080 still, then ffmpeg image2 at fixed -framerate 24 from one frame
file per output frame (no concat duration rounding; CUT 103 v2 lesson).
Stills are JPEG q95 (NOT PNG): the disk quota wall blocks 1920x1080 PNG
writes — JPEG q95 stills (~250KB each) fit the flickering headroom.
Cells (native aspect, landscape ~430x400) scale to FIT within 1080x1080
preserving aspect, centered over a blurred copy of the same cell. No squash,
no square crop of a panel. K1-K3 (1920x1280, 3:2) are CENTER-CROPPED to
1920x1080 (proportions preserved). K4/K5 (1600x1600 square CU) fit within
1080x1080 over a blurred copy (whole face kept; a 16:9 crop would cut the
afro/chin) — disclosed variation.
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax).
Run: python3 assemble104.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 528 dreamgirl_ep01_cut104_v1.mp4
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # workdir _cut104-fill-20261114/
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


# (source, duration_frames) — tiles contiguously f001..f528.
MAP = []


def add(src, dur, n=1):
    for _ in range(n):
        MAP.append((src, dur))


def cells(grid, nums, dur=2):
    return [(C(grid, f"c{n:02d}"), dur) for n in nums]


# --- BEAT A (f001-f120, lean, twos) — 60 exposures ---
add(K("K1-f001-lean-start.png"), 2)
for src, dur in (
    cells("a1", range(1, 13)) + cells("a2", range(1, 13))
    + cells("a3", [4, 7, 8, 9, 10, 11, 12]) + cells("a4", range(1, 13))
    + cells("a5", range(1, 13)) + cells("a6", [1, 2, 3, 4])
):
    MAP.append((src, dur))

# --- BEAT B (f121-f360, pitch, twos) — 120 exposures ---
add(K("K2-f121-pitch-start.png"), 2)
for src, dur in (
    cells("b1", range(1, 13)) + cells("b2r2", range(1, 13))
    + cells("b3", range(1, 13)) + cells("b4", range(1, 13))
    + cells("b5", range(1, 9)) + cells("b6", [1, 2, 4, 5, 6, 7, 8, 9])
    + cells("b7", range(1, 11))
    + cells("b8", [1, 2, 3, 5, 6, 7, 9, 10, 11])
    + cells("b9", [1, 3, 5, 7, 9, 11, 12]) + cells("b10", range(1, 13))
    + cells("b11", [1, 4, 6, 9, 12]) + cells("b12", range(1, 13))
):
    MAP.append((src, dur))

# --- BEAT C (f361-f456, finger raise, twos) — 48 exposures ---
add(K("K3-f361-finger-raise-start.png"), 2)
for src, dur in (
    cells("c1", range(1, 13))
    + cells("c3", [1, 2, 4, 5, 6, 7, 8, 9, 10, 11, 12])
    + cells("c4", range(1, 13)) + cells("c5", range(1, 13))
):
    MAP.append((src, dur))

# --- BEAT D (f457-f528, grin peak + CU, twos except the snap on ones) — 43 exposures ---
add(K("K4-f457-grin-peak-cu.png"), 2)                       # f457-458
for src, dur in cells("d1", range(1, 11)):                  # f459-478
    MAP.append((src, dur))
MAP.append((C("d1", "c11"), 1))                             # f479 (1f bridge)
MAP.append((C("d1", "c12"), 1))                             # f480 (ones start)
for src, dur in cells("d2", range(1, 13), dur=1):           # f481-492 (ones)
    MAP.append((src, dur))
for src, dur in cells("d3", range(1, 11)):                  # f493-512
    MAP.append((src, dur))
for src, dur in cells("d4", range(1, 8)):                   # f513-526
    MAP.append((src, dur))
add(K("K5-f527-laugh-end-cu.png"), 2)                       # f527-528

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 528, f"MAP tiles to {total}, not 528!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/22.0:.2f}  exposures/sec: {len(MAP)/22.0:.2f}")
holds = [s for s, d in MAP if d == 4]
print(f"holds (4f): {len(holds)}")
ones = [s for s, d in MAP if d == 1]
print(f"ones (1f): {len(ones)}")


def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w == 1920 and h == 1280:  # K key, 3:2 -> center-crop to 16:9 (proportions kept)
        frame = im.crop((0, 100, 1920, 1180))
    elif w == 2048 and h == 1152:  # K key, 16:9
        frame = im.resize((1920, 1080), Image.LANCZOS)
    else:  # douga cell or square CU key: fit within 1080x1080 over blurred self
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

# Deterministic frame list: one still path per output frame (528 lines).
idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (528 frames)")

# concat list (same order, durations) — kept for the CUT 103 ffmpeg shape.
with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.jpg'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.jpg'\n")
print("concat.txt written")


# Timesheet: one row per output frame (528 rows).
def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"  # e.g. "a4 c01"


def beat_of(fr):
    if fr <= 120:
        return "A-lean"
    if fr <= 360:
        return "B-pitch"
    if fr <= 456:
        return "C-finger"
    return "D-grin-CU"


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
print("timesheet.csv written (528 rows)")

# Write the per-frame files for image2 encode (symlinks keep disk down).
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
