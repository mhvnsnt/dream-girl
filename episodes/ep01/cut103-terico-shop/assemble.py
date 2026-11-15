#!/usr/bin/env python3
"""CUT 103 assembly — 432f / 18.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 (assemble.py) — render each UNIQUE drawing ONCE to a
1920x1080 still, then ffmpeg's concat demuxer builds the mp4 from stills +
durations (no 432 intermediate frames).
Stills are JPEG q95 (NOT v4's PNG): the disk quota wall (Errno 122) blocked
1920x1080 PNG writes (~1.6MB each, stuck at 6/211 after 8 retries) — JPEG
q95 stills (~250KB each) fit the flickering headroom. Visually lossless at
the crf 18 encode; disclosed variation, not a quality cut.
Square douga cells (432x432) scale to 1080x1080 centered over a blurred copy
of the same cell (same room, reads as a wider shot). K keys render full-bleed:
3:2 keys (1920x1280) are CENTER-CROPPED to 1920x1080 (proportions preserved,
NOT squashed — v4 squashed; this is a deliberate fix); 16:9 keys scale direct.
RE-CROP v2 (2026-11-15): cells are TRUE panel boxes at native aspect —
portrait ~300x550 (4x3 grids), ~410x550 (3x3 grids), landscape ~456x400 (A6,
C3 square ~437x440). Portrait/landscape cells scale to FIT within 1080x1080
preserving aspect, centered over a blurred copy of the same cell. No squash,
no square crop of a panel.
No interpolation, no zoompan, no re-generation — crop only.
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (see GATE-REPORT.md ASSEMBLY NOTE — flat cells have no
BG/FG separation, so a translation would be a pan, not parallax).
Run: python3 assemble.py
Then: ffmpeg -f concat -safe 0 -i concat.txt -vsync cfr -r 24 -pix_fmt yuv420p -c:v libx264 -crf 18 -frames:v 432 dreamgirl_ep01_cut103_v1.mp4
(v4 lesson: -vsync vfr miscounts; use cfr + trim to exactly 432f.)
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # workdir _cut103-fill-20261114/
KEYS = os.path.join(BASE, "keys")
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
STILLS = os.path.join(BASE, "stills")
os.makedirs(STILLS, exist_ok=True)


def K(n):
    return os.path.join(KEYS, n)


def C(grid, cell):
    return os.path.join(CELLS, grid, f"{cell}.png")


# (source, duration_frames) — tiles contiguously f001..f432.
MAP = []


def add(src, dur, n=1):
    for _ in range(n):
        MAP.append((src, dur))


def cells(grid, nums):
    return [(C(grid, f"c{n:02d}"), 2) for n in nums]


# --- BEAT A (f001-f120, vinyl lift, twos) ---
# 57 cells + K1 + K2 (59 drawings, K2 held 4f). A6 (new grid, 2026-11-15)
# supplies 5 cells: the true A2/A3 panel counts (9 each, not 12) left Beat A
# 6 slots short; A6 closes 5, K2's 4f hold closes the 6th. A6 cells spread
# by vinyl height (framing jumps disclosed; vinyl height progresses).
add(K("K1-f001-lift-start.png"), 2)
for src, dur in (
    cells("a4", [1, 2, 3]) + [(C("a3", "c01"), 2), (C("a6", "c01"), 2)]
    + cells("a4", [4, 5, 6, 7, 8]) + cells("a1", [1, 2, 3]) + [(C("a6", "c04"), 2)]
    + cells("a4", [9, 10, 11, 12]) + cells("a1", [4, 5, 6, 7])
    + cells("a1", [8, 9, 10, 11]) + cells("a2", [1, 2, 3, 4]) + cells("a5", [1, 2, 3])
    + cells("a2", [5, 6, 7, 8, 9]) + cells("a5", [4, 5, 6]) + cells("a3", [2, 3, 4, 5])
    + [(C("a6", "c08"), 2)]
    + cells("a5", [7, 8, 9]) + cells("a3", [6, 7, 8, 9]) + [(C("a1", "c12"), 2), (C("a6", "c10"), 2)]
    + [(C("a5", "c10"), 2), (C("a6", "c12"), 2)]
):
    MAP.append((src, dur))
add(K("K2-f120-vinyl-up.png"), 4)  # HOLD: beat-end settle (4f)

# --- BEAT B (f121-f312, talk, twos) ---
add(K("K3-f121-talk-start.png"), 2)
for i in range(1, 13):
    add(C("b7", f"c{i:02d}"), 2)
add(C("b7", "c12"), 2)  # HOLD extra: phrase boundary after "this one?" (c12 now 4f total)
for g, c in [("b1", "c04"), ("b1", "c08"), ("b1", "c12"), ("b2", "c04"), ("b2", "c08"),
             ("b2", "c12"), ("b3", "c04"), ("b3", "c08"), ("b3", "c12"), ("b4", "c04"),
             ("b4", "c08"), ("b4", "c12"), ("b5", "c04"), ("b5", "c08"), ("b5", "c12"),
             ("b6", "c08"), ("b6", "c12")]:
    add(C(g, c), 2)
add(C("b6", "c12"), 2)  # HOLD extra: after "refines you."
for g, nums in [("b1", [1, 2, 3, 5, 6, 7, 9, 10, 11]), ("b2", [1, 2, 3, 5, 6, 7, 9, 10, 11]),
                ("b3", [1, 2, 3, 5, 6, 7, 9, 10, 11]), ("b4", [1, 2, 3, 7, 9, 10, 11]),
                ("b5", [1, 2, 3, 5, 6, 7, 9, 10, 11]), ("b6", [4, 5, 6, 7, 9, 10, 11])]:
    for n in nums:
        add(C(g, f"c{n:02d}"), 2)
add(C("b6", "c11"), 2)  # HOLD extra: after "you'll hear it."
for i in range(1, 13):
    add(C("b8", f"c{i:02d}"), 2)
add(C("b8", "c12"), 2)  # HOLD extra: beat-end pause into laugh

# --- BEAT C (f313-f432, laugh, twos) ---
add(K("K4-f313-laugh-start.png"), 2)
for g in ["c1r2", "c2r2", "c3", "c4"]:
    for i in range(1, 13):
        add(C(g, f"c{i:02d}"), 2)
for i in range(1, 10):
    add(C("c6", f"c{i:02d}"), 2)
add(K("K6-laugh-peak-single.png"), 2)
add(K("K5-f432-laugh-settle.png"), 2)

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  slots (2f each): {total//2}  total frames: {total}")
assert total == 432, f"MAP tiles to {total}, not 432!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/18.0:.2f}  exposures/sec: {(total//2)/18.0:.2f}")
holds = [s for s, d in MAP if d == 4]
print(f"holds (4f): {len(holds)}")


def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w == 1920 and h == 1280:  # K key, 3:2 -> center-crop to 16:9 (proportions kept)
        frame = im.crop((0, 100, 1920, 1180))
    elif w == 2048 and h == 1152:  # K key, 16:9
        frame = im.resize((1920, 1080), Image.LANCZOS)
    else:  # douga cell, native aspect (portrait ~300x550, landscape ~456x400, square ~437x440)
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

# concat list: still + duration (seconds). Last still repeated (demuxer quirk).
idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.jpg'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.jpg'\n")
print("concat.txt written")

# Deterministic frame list (v2 fix): one still path per output frame (432 lines).
# The concat demuxer's fractional durations (0.083333s) rounded in ffmpeg's
# cfr logic and jittered 37/211 exposures off twos in v1 (16x 1f, 21x 3f).
# v2 feeds image2 at a fixed -framerate 24: exactly one frame per file, no
# duration rounding, every drawing on its boarded frames.
with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (432 frames)")

# Timesheet: one row per output frame (432 rows).
def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"  # e.g. "a4 c01"


def beat_of(fr):
    return "A-lift" if fr <= 120 else ("B-talk" if fr <= 312 else "C-laugh")


with open(os.path.join(BASE, "timesheet.csv"), "w") as f:
    f.write("frame,drawing,beat,note\n")
    fr = 0
    prev_src = None
    for src, dur in MAP:
        for j in range(dur):
            fr += 1
            # HOLD = any frame past the first 2f of a drawing's run, or any frame
            # of a repeat entry (the 4 phrase-boundary hold extras in Beat B).
            note = "HOLD" if (j >= 2 or src == prev_src) else ""
            f.write(f"{fr},{label(src)},{beat_of(fr)},{note}\n")
        prev_src = src
print("timesheet.csv written (432 rows)")
