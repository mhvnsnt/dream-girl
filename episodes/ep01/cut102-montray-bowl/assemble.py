#!/usr/bin/env python3
"""CUT 102 satsuei assembly (CUT 101 v4 concat route).
264 unique drawings -> 480f @24fps, 1920x1080 mp4, 20.0s.
Each drawing held static for its exposure (twos = 2f, Beat E ones = 1f).
NO pan/zoom/slide in post — framing moves live IN the drawings.
Frame: blurred-fill pillarbox (CUT101 v4 route) — cell scaled to cover
1920x1080, Gaussian-blurred + darkened as the fill; sharp cell fit to
1080 height (1228x1080) centered. Static composite, not a move.
Run: python3 assemble.py  (writes assembly_frames/*.png, then cut102.mp4)
Verify: ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames,duration,r_frame_rate -of csv cut102.mp4
"""
import os, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(BASE, "grids", "cells")
FRAMES = os.path.join(BASE, "assembly_frames")
OUT = os.path.join(BASE, "cut102.mp4")
W, H = 1920, 1080
CW, CH = 464, 408

# (grid_dir, cell, exposure_frames) in cut order. Frame numbers derived.
MAP = []
def beat(grid, cells, exposure):
    for c in cells:
        MAP.append((grid, c, exposure))

# Beat A f001-096 twos 48 — G01 c01-12, G02 c01-12, G03 c03-12, G04 c01-04+c12, G-A-r2 c03-11
beat("g01", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g02", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g03", [f"c{i:02d}" for i in range(3, 13)], 2)
beat("g04", ["c01", "c02", "c03", "c04", "c12"], 2)
beat("g-a-r2", [f"c{i:02d}" for i in range(3, 12)], 2)
# Beat B f097-240 twos 72 — G-B-r2b c01-07 (replaces G04 c05-11 spares:
# tight MS, board below frame + border remnant; see GATE-REPORT-DOUGA-B-complete
# addendum), G05 c03-12, G06 c01-12, G07 c03-12, G08 c03-12, G09 c01-12, G-B-r2 c01-11
beat("g-b-r2b", [f"c{i:02d}" for i in range(1, 8)], 2)
beat("g05", [f"c{i:02d}" for i in range(3, 13)], 2)
beat("g06", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g07", [f"c{i:02d}" for i in range(3, 13)], 2)
beat("g08", [f"c{i:02d}" for i in range(3, 13)], 2)
beat("g09", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g-b-r2", [f"c{i:02d}" for i in range(1, 12)], 2)
# Beat C f241-312 twos 36 — G11 c01-12, G12 c01-05+c09-12, G13 c01-04+c06-12, G-C-r2 c01-04
beat("g11", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g12", ["c01", "c02", "c03", "c04", "c05", "c09", "c10", "c11", "c12"], 2)
beat("g13", ["c01", "c02", "c03", "c04", "c06", "c07", "c08", "c09", "c10", "c11", "c12"], 2)
beat("g-c-r2", ["c01", "c02", "c03", "c04"], 2)
# Beat D f313-384 twos 36 — G14 c01-04+c06-08+c10-12, G15 c01-12, G16 c01-12, G-D-r2 c01-03
beat("g14", ["c01", "c02", "c03", "c04", "c06", "c07", "c08", "c10", "c11"], 2)  # 9 cells; c12 BANKED spare (see note below)
beat("g15", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g16", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g-d-r2", ["c01", "c02", "c03"], 2)
# Beat E f385-432 ONES 48 — G17 c01-12, G18 c02-12, G19 c01-12, G20 c01-12, G-EF-r2 c01
beat("g17", [f"c{i:02d}" for i in range(1, 13)], 1)
beat("g18", [f"c{i:02d}" for i in range(2, 13)], 1)
beat("g19", [f"c{i:02d}" for i in range(1, 13)], 1)
beat("g20", [f"c{i:02d}" for i in range(1, 13)], 1)
beat("g-ef-r2", ["c01"], 1)
# Beat F f433-480 twos 24 — G21 c01-12, G22 c01-10+c12, G-EF-r2 c09
beat("g21", [f"c{i:02d}" for i in range(1, 13)], 2)
beat("g22", ["c01", "c02", "c03", "c04", "c05", "c06", "c07", "c08", "c09", "c10", "c12"], 2)
beat("g-ef-r2", ["c09"], 2)

assert len(MAP) == 264, f"drawings {len(MAP)} != 264"
# NOTE (2026-11-15, assembly): GATE-REPORT-DOUGA-CD.md + EF.md both list 10
# usable G14 cells (c01-04, c06-08, c10-12) but count 9 and map G14 to
# f313-f330 = 9 drawings at twos. G14 c12 is therefore BANKED as a spare
# (air, cap on, board under feet — clean cell, just surplus to the 36-draw
# Beat D math: 9 + 12 + 12 + 3 = 36). No drawing is double-counted.
total = sum(e for _, _, e in MAP)
assert total == 480, f"frames {total} != 480"

def composite(cell_path):
    im = Image.open(cell_path).convert("RGB")
    assert im.size == (CW, CH), f"{cell_path} size {im.size}"
    # blurred cover fill, computed at half res then upscaled (same look, ~4x faster)
    s = max(960 / CW, 540 / CH)
    bg = im.resize((int(CW * s) + 1, int(CH * s) + 1), Image.LANCZOS)
    x = (bg.width - 960) // 2; y = (bg.height - 540) // 2
    bg = bg.crop((x, y, x + 960, y + 540)).filter(ImageFilter.GaussianBlur(20))
    bg = ImageEnhance.Brightness(bg).enhance(0.7)
    bg = bg.resize((W, H), Image.LANCZOS)
    # sharp foreground fit to height
    fg = im.resize((1228, H), Image.LANCZOS)
    bg.paste(fg, ((W - 1228) // 2, 0))
    return bg

def main():
    missing = [f"{g}/{c}.png" for g, c, _ in MAP
               if not os.path.exists(os.path.join(CELLS, g, f"{c}.png"))]
    if missing:
        print(f"MISSING {len(missing)} cells:"); [print(" ", m) for m in missing]
        sys.exit(1)
    os.makedirs(FRAMES, exist_ok=True)
    f = 1
    for g, c, exp in MAP:
        frame = composite(os.path.join(CELLS, g, f"{c}.png"))
        for _ in range(exp):
            frame.save(os.path.join(FRAMES, f"f{f:04d}.jpg"), quality=92)
            f += 1
    assert f - 1 == 480, f"wrote {f-1} frames"
    print(f"wrote 480 frames from 264 drawings -> {FRAMES}")
    cmd = ["ffmpeg", "-y", "-framerate", "24", "-i",
           os.path.join(FRAMES, "f%04d.jpg"),
           "-vsync", "cfr", "-r", "24", "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast",
           "-movflags", "+faststart", OUT]
    r = subprocess.run(cmd, capture_output=True, text=True)
    print(r.stdout[-2000:] if r.stdout else "")
    if r.returncode != 0:
        print(r.stderr[-3000:]); sys.exit(r.returncode)
    print(f"encoded {OUT}")
    probe = subprocess.run(
        ["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
         "-show_entries", "stream=nb_read_frames,duration,r_frame_rate",
         "-of", "default=noprint_wrappers=1", OUT],
        capture_output=True, text=True)
    print(probe.stdout)

if __name__ == "__main__":
    main()
