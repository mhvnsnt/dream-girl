#!/usr/bin/env python3
"""CUT 108 satsuei assembly — FULL CUT: Beats A+B+C (f001-480, 20.0s).
Beat C (P-028 ECU, f385-480) from the Beat C follow-up lane
(~/workspace/_cut108-beatc-20261115/): 48 strict cells, grids G35-G40.
A+B MAP copied VERBATIM from the A+B lane's build108.py (commit a6da6fa).
240 unique drawings -> 480f @24fps, 1920x1080 mp4, 20.0s, twos throughout.
CUT 101 v4 concat route: blurred-fill pillarbox, sharp cell fit to 1080h
centered, JPEG stills q92, ffmpeg image2 @24fps, -vsync cfr -r 24, crf 18.
NO pan/zoom/slide in post; framing lives in the drawings. NO -shortest
(no audio in this cut).
A+B cells are 400x400 (fill lane); Beat C cells are 349-410 square
(per-grid min-interior squares) — composite resizes every cell to 1080x1080,
so on-screen size is identical.
Frames + mp4 render to /tmp (quota wall workaround, per A+B lane), then the
finished mp4 is moved into the workdir.
Run: python3 build108-full.py
Verify: ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames,duration,r_frame_rate -of csv \
  dreamgirl_ep01_cut108_v1.mp4
"""
import os, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
AB_CELLS = "/home/hatch/workspace/_cut108-fill-20261114/grids/cells"
C_CELLS = os.path.join(BASE, "grids", "cells")
FRAMES = "/tmp/cut108_full_frames"
OUT = "/tmp/dreamgirl_ep01_cut108_v1.mp4"
W, H = 1920, 1080

def cells(grid, nums):
    return [(grid, f"c{n:02d}") for n in nums]

def rng(a, b):
    return list(range(a, b + 1))

# Beat A f001-288, twos, 144 drawings — VERBATIM from build108.py (a6da6fa).
A = []
A += cells("g17", [1, 2, 3, 4, 5, 6])
A += cells("g01-r2", [1, 2, 3, 5])
A += cells("g21", [5, 1, 2])
A += cells("g31", [1, 2, 3, 4, 5])
A += cells("g32", [1, 2, 3])
A += cells("g09", [1])
A += cells("g10", [1, 2, 3, 4])
A += cells("g02-r2", [1, 2])
A += cells("g03-r2", [1, 2, 4, 5])
A += cells("g09", [4, 5, 8])
A += cells("g13", [1, 2, 5])
A += cells("g17", [8, 9, 12])
A += cells("g29", [1, 2, 3, 4])
A += cells("g21", [3, 4, 6, 7, 8, 9, 10, 11, 12])
A += cells("g32", [4, 6, 7, 9, 10, 12])
A += cells("g11", [1, 3, 4, 6, 7, 8, 9, 10, 11, 12])
A += cells("g03-r2", [7, 8, 11])
A += cells("g13", [9, 11, 12])
A += cells("g01-r2", [9, 10, 11])
A += cells("g29", [5, 6, 7, 8, 9, 10, 11, 12])
A += cells("g14", [1, 3, 5, 9])
A += cells("g12", rng(1, 12))
A += cells("g18", rng(1, 12))
A += cells("g16", rng(1, 12))
A += cells("g20", rng(1, 12))
A += cells("g09", [12])
A += cells("g10", [12])
A += cells("g19", [1, 2, 3])
# Beat B f289-384, twos, 48 drawings — VERBATIM from build108.py.
B = []
B += cells("g04", rng(1, 12))
B += cells("g15", [1, 2, 4, 5, 6, 7, 8, 10, 11, 12])
B += cells("g22", rng(1, 12))
B += cells("g24", rng(1, 12))
B += cells("g30", [11, 12])
# Beat C f385-480, twos, 48 drawings — Beat C follow-up lane (this workdir).
# Grouped by grid so bead-colour/framing changes land at grid boundaries.
C = []
C += cells("g35", [4, 8, 12])
C += cells("g36", [3, 4, 6, 7, 8, 9, 10, 11, 12])
C += cells("g37", rng(1, 12))
C += cells("g38", rng(1, 12))
C += cells("g39", [3, 4, 5, 6, 7, 8, 9, 10, 11])
C += cells("g40", [3, 7, 11])

MAP = ([("A", g, c, 2) for (g, c) in A]
       + [("B", g, c, 2) for (g, c) in B]
       + [("C", g, c, 2) for (g, c) in C])
assert len(A) == 144, f"Beat A {len(A)} != 144"
assert len(B) == 48, f"Beat B {len(B)} != 48"
assert len(C) == 48, f"Beat C {len(C)} != 48"
assert len(MAP) == 240, f"drawings {len(MAP)} != 240"
assert len(set((b, g, c) for b, g, c, _ in MAP)) == 240, "duplicate cell in MAP"
assert set(A).isdisjoint(set(B)) and set(B).isdisjoint(set(C)) \
    and set(A).isdisjoint(set(C)), "beat overlap"
assert sum(e for _, _, _, e in MAP) == 480, "frames != 480"

def cell_path(beat, grid, cell):
    root = AB_CELLS if beat in ("A", "B") else C_CELLS
    return os.path.join(root, grid, f"{cell}.png")

def composite(path):
    im = Image.open(path).convert("RGB")
    cw, ch = im.size
    assert cw == ch, f"{path} not square {im.size}"
    s = max(960 / cw, 540 / ch)
    bg = im.resize((int(cw * s) + 1, int(ch * s) + 1), Image.LANCZOS)
    x = (bg.width - 960) // 2; y = (bg.height - 540) // 2
    bg = bg.crop((x, y, x + 960, y + 540)).filter(ImageFilter.GaussianBlur(20))
    bg = ImageEnhance.Brightness(bg).enhance(0.7)
    bg = bg.resize((W, H), Image.LANCZOS)
    fg = im.resize((H, H), Image.LANCZOS)
    bg.paste(fg, ((W - H) // 2, 0))
    return bg

def main():
    missing = [(b, g, c) for b, g, c, _ in MAP
               if not os.path.exists(cell_path(b, g, c))]
    if missing:
        print(f"MISSING {len(missing)} cells:")
        [print(" ", b, g, c) for b, g, c in missing]
        sys.exit(1)
    os.makedirs(FRAMES, exist_ok=True)
    f = 1
    for beat, g, c, exp in MAP:
        frame = composite(cell_path(beat, g, c))
        for _ in range(exp):
            frame.save(os.path.join(FRAMES, f"f{f:04d}.jpg"), quality=92)
            f += 1
    assert f - 1 == 480, f"wrote {f-1} frames"
    print(f"wrote 480 frames from 240 drawings -> {FRAMES}")
    cmd = ["ffmpeg", "-y", "-framerate", "24", "-i",
           os.path.join(FRAMES, "f%04d.jpg"),
           "-vsync", "cfr", "-r", "24", "-c:v", "libx264",
           "-pix_fmt", "yuv420p", "-crf", "18", "-preset", "veryfast",
           "-movflags", "+faststart", OUT]
    r = subprocess.run(cmd, capture_output=True, text=True)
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
