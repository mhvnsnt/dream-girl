#!/usr/bin/env python3
"""CUT 105 assembly — 480f / 20.0s / 24fps / 1920x1080. v2 map (lane 2).
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 103 v4 / CUT 104 v1 — render each UNIQUE drawing
ONCE to a 1920x1080 still, then ffmpeg image2 at fixed -framerate 24 from
one frame file per output frame (no concat duration rounding; CUT 103 v2
lesson). Stills are JPEG q95 (NOT PNG): the disk quota wall blocks
1920x1080 PNG writes — JPEG q95 stills (~250KB each) fit the flickering
headroom. Cells (native aspect) scale to FIT within 1080x1080 preserving
aspect, centered over a blurred copy of the same cell. No squash, no
square crop of a panel. K1-K3 (1920x1280, 3:2) are CENTER-CROPPED to
1920x1080 (proportions preserved). K4 does NOT exist (fresh request failed
on output write; runtime instruction: do NOT repeat) — b4-c12 is the end.
No interpolation, no zoompan, no re-generation — crop only.
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax).
Run: python3 assemble105.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 480 dreamgirl_ep01_cut105_v1.mp4
Then mux sfx/phone-blip.wav at -itsoffset 8.0 (f193-216), -t 20, NO -shortest.
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # workdir _cut105-fill-20261114/
KEYS = os.path.join(BASE, "keys")
CELLS = os.path.join(BASE, "drawings", "douga", "cells")
STILLS = os.path.join(BASE, "stills")
FRAMES = os.path.join(BASE, "frames")
os.makedirs(STILLS, exist_ok=True)
os.makedirs(FRAMES, exist_ok=True)
os.makedirs(KEYS, exist_ok=True)

# Fresh keys (lane 2, media-generation webp in workdir root) -> keys/*.png
KEY_WEBP = {
    "K1-f001-scroll-start.png": "media-generation-key-k1-f001-scroll-start-0-88ce731a-2348-4f2b-be06-262ea729ed02.webp",
    "K2-f197-lookup-start.png": "media-generation-key-k2-f193-lookup-start-0-4bbd7ffc-a644-4b8f-90d0-acaa86016272.webp",
    "K3-f289-grin-start.png": "media-generation-key-k3-f289-grin-start-0-93222e70-4d2f-4f43-bff2-ae665142d1e7.webp",
}
for png, webp in KEY_WEBP.items():
    dst = os.path.join(KEYS, png)
    if not os.path.exists(dst):
        Image.open(os.path.join(BASE, webp)).convert("RGB").save(dst)
        print(f"key converted: {png}")


def K(n):
    return os.path.join(KEYS, n)


def C(grid, cell):
    return os.path.join(CELLS, grid, f"{cell}.png")


# (source, duration_frames) — tiles contiguously f001..f480.
MAP = []


def cells(grid, nums, dur=2):
    return [(C(grid, f"c{n:02d}"), dur) for n in nums]


# --- BEAT A (f001-f192, scroll, twos) — 96 exposures, 96 unique ---
MAP.append((K("K1-f001-scroll-start.png"), 2))               # f001-002
for src, dur in (
    cells("a1", range(2, 13))                                # f003-024
    + cells("a2", range(1, 13))                              # f025-048
    + cells("a3", range(1, 13))                              # f049-072
    + cells("a4", range(1, 13))                              # f073-096
    + cells("a5r2", range(1, 13))                            # f097-120
    + cells("a6", range(1, 6))                               # f121-130
    + cells("a7", range(1, 10))                              # f131-148
    + cells("a8", range(1, 9))                               # f149-164
    + cells("a9", range(1, 13))                              # f165-188
    + cells("a10", range(1, 3))                              # f189-192
):
    MAP.append((src, dur))

# --- BEAT B (f193-f288, look up, twos) — 48 exposures, 48 unique ---
for src, dur in cells("a7", [10, 11]):                       # f193-196
    MAP.append((src, dur))
MAP.append((K("K2-f197-lookup-start.png"), 2))                # f197-198
for src, dur in (
    cells("a8", range(9, 13))                                # f199-206
    + cells("b1", range(1, 13))                              # f207-230
    + cells("b2", range(1, 13))                              # f231-254
    + cells("b5", range(1, 13))                              # f255-278
    + cells("b6", range(1, 6))                               # f279-288
):
    MAP.append((src, dur))

# --- BEAT C (f289-f480, grin, twos) — 96 exposures, 96 unique ---
MAP.append((K("K3-f289-grin-start.png"), 2))                  # f289-290
MAP.append((C("b6", "c06"), 2))                              # f291-292 bridge
for src, dur in (
    cells("c1", range(3, 13))                                # f293-312
    + cells("c7", range(1, 13))                              # f313-336
    + cells("c5", range(1, 13))                              # f337-360
    + cells("c3", range(1, 13))                              # f361-384
    + cells("c6", range(1, 13))                              # f385-408
    + cells("c4", range(1, 9))                               # f409-424
    + cells("c8", range(1, 13))                              # f425-448
    + cells("c9", range(1, 5))                               # f449-456
    + cells("b4", range(1, 13))                              # f457-480
):
    MAP.append((src, dur))

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 480, f"MAP tiles to {total}, not 480!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/20.0:.2f}  exposures/sec: {len(MAP)/20.0:.2f}")
assert unique == 240, f"unique {unique}, not 240!"
holds = [s for s, d in MAP if d > 2]
print(f"holds (>2f): {len(holds)}")
ones = [s for s, d in MAP if d == 1]
print(f"ones (1f): {len(ones)}")


def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w == 1920 and h == 1280:  # K key, 3:2 -> center-crop to 16:9 (proportions kept)
        frame = im.crop((0, 100, 1920, 1180))
    elif w == 2048 and h == 1152:  # K key, 16:9
        frame = im.resize((1920, 1080), Image.LANCZOS)
    else:  # douga cell: fit within 1080x1080 over blurred self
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

# Deterministic frame list: one still path per output frame (480 lines).
idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (480 frames)")

# concat list (same order, durations) — kept for the CUT 103 ffmpeg shape.
with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.jpg'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.jpg'\n")
print("concat.txt written")


# Timesheet: one row per output frame (480 rows), CUT 104 format.
def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"  # e.g. "a4 c01"


def beat_of(fr):
    if fr <= 192:
        return "A-scroll"
    if fr <= 288:
        return "B-lookup"
    return "C-grin"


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
print("timesheet.csv written (480 rows)")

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
