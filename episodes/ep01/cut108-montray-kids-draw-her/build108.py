#!/usr/bin/env python3
"""CUT 108 satsuei assembly — PARTIAL: Beats A+B only (f001-384, 16.0s).
Beat C (P-028 ECU, f385-480) is BLOCKED: all 4 ECU grids failed on output
write (disk quota wall) and the runtime barred re-issuing them; see
CHECKPOINT.md + GATE-REPORT.md. The coordinator authorizes Beat C next.
192 unique drawings -> 384f @24fps, 1920x1080 mp4, 16.0s, twos throughout.
CUT 101 v4 concat route (CUT 102 assemble.py): blurred-fill pillarbox, sharp
cell fit to 1080h centered, JPEG stills q92, ffmpeg image2 @24fps,
-vsync cfr -r 24, crf 18. NO pan/zoom/slide in post; framing lives in the
drawings. NO -shortest (no audio in this cut).
Cells are 400x400 (crop108.py). Foreground fit: 1080x1080 centered.
Run: python3 build108.py
Verify: ffprobe -v error -count_frames -select_streams v:0 \
  -show_entries stream=nb_read_frames,duration,r_frame_rate -of csv \
  dreamgirl_ep01_cut108_ab_v1.mp4
"""
import os, subprocess, sys
from PIL import Image, ImageFilter, ImageEnhance

BASE = os.path.dirname(os.path.abspath(__file__))
CELLS = os.path.join(BASE, "grids", "cells")
FRAMES = "/tmp/cut108_ab_frames"
OUT = "/tmp/dreamgirl_ep01_cut108_ab_v1.mp4"
# NOTE 2026-11-15: quota wall (Errno 122) blocked workspace writes during the
# first assembly run (15/384 frames landed). Frames + mp4 render to /tmp per
# the brief (compute in /tmp, move results in after the wall clears); the
# finished mp4 is then moved into the workdir + staged to the branch.
W, H = 1920, 1080
CW, CH = 400, 400

def cells(grid, nums):
    return [(grid, f"c{n:02d}") for n in nums]

def rng(a, b):
    return list(range(a, b + 1))

# Beat A f001-288, twos, 144 drawings — kids draw, drawing grows, complete.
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
# Beat B f289-384, twos, 48 drawings — Montray leans in, grin fades.
B = []
B += cells("g04", rng(1, 12))
B += cells("g15", [1, 2, 4, 5, 6, 7, 8, 10, 11, 12])
B += cells("g22", rng(1, 12))
B += cells("g24", rng(1, 12))
B += cells("g30", [11, 12])

MAP = [(g, c, 2) for (g, c) in (A + B)]
assert len(A) == 144, f"Beat A {len(A)} != 144"
assert len(B) == 48, f"Beat B {len(B)} != 48"
assert len(MAP) == 192, f"drawings {len(MAP)} != 192"
assert len(set((g, c) for g, c, _ in MAP)) == 192, "duplicate cell in MAP"
assert set(A).isdisjoint(set(B)), "A/B overlap"
assert sum(e for _, _, e in MAP) == 384, "frames != 384"

def composite(cell_path):
    im = Image.open(cell_path).convert("RGB")
    assert im.size == (CW, CH), f"{cell_path} size {im.size}"
    s = max(960 / CW, 540 / CH)
    bg = im.resize((int(CW * s) + 1, int(CH * s) + 1), Image.LANCZOS)
    x = (bg.width - 960) // 2; y = (bg.height - 540) // 2
    bg = bg.crop((x, y, x + 960, y + 540)).filter(ImageFilter.GaussianBlur(20))
    bg = ImageEnhance.Brightness(bg).enhance(0.7)
    bg = bg.resize((W, H), Image.LANCZOS)
    fg = im.resize((H, H), Image.LANCZOS)
    bg.paste(fg, ((W - H) // 2, 0))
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
    assert f - 1 == 384, f"wrote {f-1} frames"
    print(f"wrote 384 frames from 192 drawings -> {FRAMES}")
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
