#!/usr/bin/env python3
"""CUT 110 assembly — 528f / 22.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP.md, same list).
Method: CUT 101 v4 / CUT 103 v2 / CUT 109 — render each UNIQUE drawing ONCE
to a 1920x1080 still (JPEG q95), then ffmpeg image2 at fixed -framerate 24
from one frame file per output frame (no concat duration rounding; CUT 103
v2 lesson: fractional durations jittered 37/211 exposures off twos).
Stills are JPEG q95 (workspace volume, no /tmp tmpfs constraint).
Keys: K1 1920x1280 (3:2) CENTER-CROPPED to 1920x1080 (proportions kept, NOT
squashed); K2/K3 2048x1152 (16:9) resized direct.
Cells (native aspect ~410-447x380-424, landscape 4x3 grids) scale to FIT
within 1080x1080 preserving aspect, centered over a blurred copy of the same
cell. No squash, no square crop of a panel.
Beat B (label CU) is ANGLE-ORDERED, not row-major: the label turns in steps
U -> R45 -> R90 -> X (upside-down) -> L135 -> L90 -> L45 (0deg -> 315deg
clockwise). The generated angle pool has no 135deg intermediates and clusters
at upright/upside-down, so the turn reads STEPPED (7 visible steps over 6s),
not a smooth spin — disclosed in FRAME-MAP.md / GATE-REPORT.md. The two
holds land at the turn's beats: K2 4f at the start, b1c07 4f at the
upside-down peak.
No interpolation, no zoompan, no re-generation — crop only.
ROUND 1 (2026-11-15, quality-loop run 109 gaps): A10 re-generated as a10-r3
(warm brown skin, full color — the v1 A10 B&W wash is replaced, 12 cells
1:1); Beat B gains 2 new drawings (b7-r3 c05 @345deg, c04 @0deg) completing
the label turn to upright, both 4f holds removed (K2 2f, b1c07 2f) -> 264
unique drawings = 12.00/sec, 0 holds. Beat B cells (all b-grids) render
FULL-BLEED 16:9 center-crop to match K2 (v1 f245 key->cell reframing step
is gone); A/C MS cells stay fit-in-1080 over blurred surround (a 16:9 crop
decapitates Terico — eye-tested, disclosed in GATE-REPORT.md).
No drift translation (flat cells have no BG/FG separation; a translation
would be a pan, not parallax — NO-STILLS-WITH-PANS-AND-ZOOMS law).
Run: python3 assemble110.py
Then: ffmpeg -f image2 -framerate 24 -i frames/f%04d.jpg -pix_fmt yuv420p
       -c:v libx264 -crf 18 -frames:v 528 dreamgirl_ep01_cut110_v1.mp4
"""
import os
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


MAP = []  # (source, duration_frames)


def add(src, dur):
    MAP.append((src, dur))


def cells(grid, nums, dur=2):
    return [(C(grid, f"c{n:02d}"), dur) for n in nums]


# --- BEAT A INTRO (f001-f240, 120 drawings, twos) ---
add(K("K1-f001-intro-start.png"), 2)
for src, dur in (
    cells("a1", list(range(1, 13)))
    + cells("a2", list(range(2, 13)))  # a2 c01 UNUSED (angry face)
    + cells("a3", list(range(1, 13)))
    + cells("a4", list(range(1, 13)))
    + cells("a5", list(range(1, 13)))
    + cells("a6", list(range(1, 13)))
    + cells("a7", list(range(1, 13)))
    + cells("a8", list(range(1, 13)))
    + cells("a9", list(range(1, 13)))
    + cells("a10-r3", list(range(1, 13)))  # ROUND 1: re-gen, warm skin (v1 a10 B&W wash replaced)
):
    MAP.append((src, dur))

# --- BEAT B LABEL CU (f241-f384, 72 drawings, 0 holds = 72 exposures) ---
# ROUND 1: 264 unique / 12.00 per sec. Turn now U -> R45 -> R90 -> X ->
# L135 -> L90 -> L45 -> 345deg -> 0deg (upright). All B cells full-bleed.
add(K("K2-f241-label-start.png"), 2)  # ROUND 1: hold removed (was 4f)
# angle-ordered: U (0deg)
for g, n in [("b1", 1), ("b1", 2), ("b1", 4), ("b1", 5), ("b1", 9), ("b1", 12),
             ("b2", 1), ("b2", 9), ("b2", 12), ("b3", 1), ("b3", 12),
             ("b4", 1), ("b4", 2), ("b5", 1), ("b5", 2), ("b5", 5), ("b5", 9),
             ("b5", 12), ("b6", 1), ("b6", 2), ("b6", 5), ("b6", 12)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# R45
for g, n in [("b1", 6), ("b2", 2), ("b2", 3), ("b2", 4), ("b2", 6),
             ("b3", 4), ("b3", 5), ("b3", 8), ("b3", 10),
             ("b5", 4), ("b5", 6), ("b5", 10), ("b6", 9)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# R90
for g, n in [("b3", 9), ("b4", 4), ("b4", 6), ("b4", 9), ("b4", 10)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# X (upside-down) — first X cell held 4f (turn's peak pause)
MAP.append((C("b1", "c07"), 2))  # ROUND 1: hold removed (was 4f, upside-down peak)
for g, n in [("b1", 8), ("b1", 10), ("b1", 11), ("b2", 7), ("b2", 8), ("b2", 11),
             ("b3", 3), ("b3", 7), ("b4", 5), ("b4", 7), ("b4", 8), ("b4", 11),
             ("b5", 3), ("b5", 7), ("b5", 8), ("b5", 11),
             ("b6", 3), ("b6", 4), ("b6", 7), ("b6", 8), ("b6", 11)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# L135
for g, n in [("b3", 6), ("b3", 11), ("b4", 3), ("b6", 10)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# L90
MAP.append((C("b3", "c02"), 2))
# L45
for g, n in [("b2", 10), ("b6", 6)]:
    MAP.append((C(g, f"c{n:02d}"), 2))
# ROUND 1: turn completion — 345deg ease-out then upright 0deg (turn ends
# upright now, not mid-turn at 315deg). Both new drawings from b7-r3.
MAP.append((C("b7-r3", "c05"), 2))  # 345deg step
MAP.append((C("b7-r3", "c04"), 2))  # 0deg upright, turn complete

# --- BEAT C SMILE (f385-f528, 72 drawings, twos) ---
add(K("K3-f385-smile-start.png"), 2)
for src, dur in (
    cells("c1", list(range(2, 13)))  # c1 c01 SPARE (K3 is the beat-start)
    + cells("c2", list(range(1, 13)))
    + cells("c4", list(range(1, 13)))  # broad-grin peak
    + cells("c5", list(range(1, 13)))  # eases
    + cells("c3", list(range(1, 13)))  # soft hold
    + cells("c6", list(range(1, 13)))  # softest end
):
    MAP.append((src, dur))

total = sum(d for _, d in MAP)
print(f"map entries: {len(MAP)}  total frames: {total}")
assert total == 528, f"MAP tiles to {total}, not 528!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings used: {unique}  unique/sec: {unique/22.0:.2f}  exposures/sec: {(total//2)/22.0:.2f}")
holds = [s for s, d in MAP if d == 4]
print(f"holds (4f): {len(holds)} {[os.path.basename(s) for s in holds]}")


def render_still(src, out):
    im = Image.open(src).convert("RGB")
    w, h = im.size
    if w == 1920 and h == 1280:  # K1, 3:2 -> center-crop to 16:9
        frame = im.crop((0, 100, 1920, 1180))
    elif w == 2048 and h == 1152:  # K2/K3, 16:9
        frame = im.resize((1920, 1080), Image.LANCZOS)
    else:  # douga cell, native aspect
        # ROUND 1: trim 14px on all four sides FIRST. Every cropped cell
        # carries a sliver of its panel border lines (border pairs straddle
        # the crop lines: ~10px at the right edge, ~1-4px at the left, same
        # top/bottom). V1's pillarbox render hid them; full-bleed exposes
        # them as full-height lines (caught on the f243 + f383 own-eyes
        # gates: right line at ~97% width, left line at frame-x ~49). The
        # trim costs ~3% of edge content (background/audience slivers) and
        # removes the lines from both the sharp cell and the blurred
        # surround. Applied to ALL cells (A/C too — the same slivers show
        # at the f528/f240 frame edges in v1's own renders).
        im = im.crop((14, 14, w - 14, h - 14))
        w, h = im.size
        grid = os.path.basename(os.path.dirname(src))
        if grid.startswith("b"):  # Beat B label CU — FULL-BLEED 16:9
            # center-crop to 16:9 (label ~72-77% of frame height, matches K2).
            ch = int(w * 9 / 16)
            top = (h - ch) // 2
            frame = im.crop((0, top, w, top + ch)).resize((1920, 1080), Image.LANCZOS)
        else:  # A/C MS cells — fit-in-1080 over blurred surround (16:9 crop
            # decapitates Terico; eye-tested, disclosed in GATE-REPORT.md)
            bg = im.resize((1920, 1080), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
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
        render_still(src, out)
print(f"stills: {len(order)} in {STILLS}")

idx_of = {src: i for i, src in enumerate(order)}
fr = 0
for src, dur in MAP:
    for _ in range(dur):
        fr += 1
        link = os.path.join(FRAMES, f"f{fr:04d}.jpg")
        target = os.path.join("..", "stills", f"s{idx_of[src]:03d}.jpg")
        if os.path.islink(link) or os.path.exists(link):
            os.remove(link)
        os.symlink(target, link)
print(f"frames: {fr} links in {FRAMES}")

with open(os.path.join(BASE, "frame_stills.txt"), "w") as f:
    for src, dur in MAP:
        for _ in range(dur):
            f.write(f"stills/s{idx_of[src]:03d}.jpg\n")
print("frame_stills.txt written (528 frames)")


def label(src):
    base = os.path.basename(src)
    if src.startswith(KEYS):
        return base.replace(".png", "")
    parts = src.split(os.sep)
    return f"{parts[-2]} {base.replace('.png', '')}"


def beat_of(fr):
    return "A-intro" if fr <= 240 else ("B-label" if fr <= 384 else "C-smile")


with open(os.path.join(BASE, "timesheet.csv"), "w") as f:
    f.write("frame,drawing,beat,note\n")
    fr = 0
    prev_src = None
    for src, dur in MAP:
        for j in range(dur):
            fr += 1
            note = "HOLD" if (j >= 2 or src == prev_src) else ""
            f.write(f"{fr},{label(src)},{beat_of(fr)},{note}\n")
        prev_src = src
print("timesheet.csv written (528 rows)")
