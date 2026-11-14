#!/usr/bin/env python3
"""CUT101 v4 assembly — 480f / 20.0s / 24fps / 1920x1080.
Frame map is the single source of truth (see FRAME-MAP-v4.md, same list).
Renders each UNIQUE drawing ONCE to a 1920x1080 still, then ffmpeg's concat
demuxer builds the mp4 from stills + durations (no 480 intermediate frames —
PIL PNG saves were ~3.6s/frame under load; this route is ~10x faster).
Square douga cells (432x432) scale to 1080x1080 centered over a blurred copy
of the same cell (same room, reads as a wider shot). K keys (2048x1152) scale
full-bleed. No interpolation, no re-generation — crop only.
Run: python3 assemble.py
Then: ffmpeg -f concat -safe 0 -i concat.txt -vsync vfr -pix_fmt yuv420p -c:v libx264 -crf 18 dreamgirl_ep01_cut101_v4.mp4
"""
import os
from PIL import Image, ImageFilter

BASE = os.path.dirname(os.path.abspath(__file__))  # cut101-v4/
DRAW = os.path.join(BASE, "drawings")
CELLS = os.path.join(DRAW, "douga", "cells")
STILLS = os.path.join(BASE, "stills")
os.makedirs(STILLS, exist_ok=True)

def K(n):
    return os.path.join(DRAW, n)

def C(grid, cell):
    return os.path.join(CELLS, grid, f"{cell}.png")

# (source, duration_frames) — tiles contiguously f001..f480.
MAP = []
def add(src, dur, n=1):
    for _ in range(n):
        MAP.append((src, dur))

# --- BEAT A (f001-f144, twos) ---
add(K("K1-f001-wake.png"), 2)
for i in range(1, 13): add(C("a1r2", f"c{i:02d}"), 2)
for i in range(1, 10): add(C("a2", f"c{i:02d}"), 2)
add(C("a3a", "c01"), 2); add(C("a3a", "c02"), 2)
add(K("K2-f048-arm-rising.png"), 2)
for i in range(4, 13): add(C("a3b", f"c{i:02d}"), 2)
add(C("a3r2", "c12"), 2)
for g, c in [("a3r2","c04"),("a3r2","c05"),("a3","c03"),("a3","c04"),("a3","c05"),
             ("a3r2","c07"),("a3r2","c08"),("a3","c07"),("a3","c12"),("a3","c11"),
             ("a3","c08"),("a3r2","c11")]:
    add(C(g, c), 2)
add(K("K3-f096-mid-arc.png"), 2)
for i in range(1, 13): add(C("a5", f"c{i:02d}"), 2)
for i in range(1, 12): add(C("a4", f"c{i:02d}"), 2)
add(K("K4-f144-point-end.png"), 2)

# --- BEAT B (f145-f288, breath hold) ---
for i in range(1, 13): add(C("b1r2", f"c{i:02d}"), 6)
add(K("K5-f216-hold-breath.png"), 6)
for i in range(1, 12): add(C("b1r2", f"c{i:02d}"), 6)

# --- BEAT C (f289-f432, threes) ---
add(C("c2", "c01"), 3); add(C("c2", "c02"), 3)
for i in range(1, 11): add(C("c1", f"c{i:02d}"), 3)
for i in range(1, 5): add(C("c2r2", f"c{i:02d}"), 3)
add(K("K6-f336-stand-forming.png"), 3)
for i in range(5, 9): add(C("c2r2", f"c{i:02d}"), 3)
add(C("c2", "c04"), 3)
add(C("c3r2", "c08"), 3); add(C("c3r2", "c09"), 3)
for i in list(range(1, 8)) + [10]: add(C("c3r2", f"c{i:02d}"), 3)
add(C("c3r2", "c07"), 3)  # hold (Stand pauses while resolving)
add(C("c3r2", "c10"), 3)  # hold (Stand pauses while resolving)
add(C("c4", "c01"), 3); add(C("c4", "c02"), 3)
for i in range(3, 7): add(C("c4", f"c{i:02d}"), 3)
add(C("c4", "c06"), 3)  # hold
for i in range(7, 13): add(C("c4", f"c{i:02d}"), 3)
add(C("c4", "c12"), 3)  # hold (end of beat)

# --- BEAT D (f433-f480, twos, CU) ---
for i in range(1, 13): add(C("d1r2", f"c{i:02d}"), 2)
add(K("K7-f456-notice-cu.png"), 2)
for i in range(1, 11): add(C("d2", f"c{i:02d}"), 2)
add(K("K8-f480-end-cu.png"), 2)

total = sum(d for _, d in MAP)
print(f"drawings in map: {len(MAP)}  total frames: {total}")
assert total == 480, f"MAP tiles to {total}, not 480!"
unique = len(set(s for s, _ in MAP))
print(f"unique drawings: {unique}  DPS: {unique/20.0:.2f} (A 12 / B ~4 hold / C 8 / D 12)")

def render_still(src, out):
    im = Image.open(src).convert("RGB")
    if im.size[0] > 1000 and im.size[1] > 600:  # K key, 16:9
        frame = im.resize((1920, 1080), Image.LANCZOS)
    else:  # square douga cell
        bg = im.resize((480, 270), Image.LANCZOS).filter(ImageFilter.GaussianBlur(8))
        bg = bg.resize((1920, 1080), Image.LANCZOS)
        fg = im.resize((1080, 1080), Image.LANCZOS)
        frame = bg.copy()
        frame.paste(fg, (420, 0))
    frame.save(out)

# one still per unique source, named by its index in first-use order
order, seen = [], set()
for src, _ in MAP:
    if src not in seen:
        seen.add(src)
        order.append(src)
for idx, src in enumerate(order):
    out = os.path.join(STILLS, f"s{idx:03d}.png")
    if not os.path.exists(out):
        render_still(src, out)
print(f"stills: {len(order)} in {STILLS}")

# concat list: still + duration (seconds). Last still repeated (demuxer quirk).
idx_of = {src: i for i, src in enumerate(order)}
with open(os.path.join(BASE, "concat.txt"), "w") as f:
    for src, dur in MAP:
        f.write(f"file 'stills/s{idx_of[src]:03d}.png'\n")
        f.write(f"duration {dur/24.0:.6f}\n")
    f.write(f"file 'stills/s{idx_of[MAP[-1][0]]:03d}.png'\n")
print("concat.txt written")
