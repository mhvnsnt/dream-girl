#!/usr/bin/env python3
"""Assemble Ozzie Transformation v3 — 288f @ 24fps (12.0s), all 2D, approved grid way.
Symlink + image2 version (the rawvideo pipe fails under current memory
pressure — ffmpeg aborts rc=134; and the workspace quota wall blocks
writing the script edit + frames dir in the workdir, so everything lives
in /tmp). Symlinks point at the workdir cells; output mp4 goes to /tmp
first, then copy to proof/ when the quota allows.

Frame map v3 (single source of truth):
  A f1-36:    grid-a c01-c12 on 3s (B&W base front) — KEEP
  B f37-60:   grid-b-r2 c07-c12 on 4s (TQ unfurl) — KEEP
  TQ f61-84:  grid-tq-v3 c01-c12 on 2s (TQ return) — FRESH, PASS 12/12
  E f85-108:  grid-e-r2 (v2) c01-c12 on 2s (front return) — DECISION
  F f109-132: grid-f c01,c02,c03,c06,c09,c10,c11,c12 on 3s (hat-in) — 8 usable
  G f133-168: grid-g c01-c12 on 3s (BW Beauway front) — KEEP
  Z1 f169-192: grid-z1-r2 11 usable on 2s + turn-1 Z1 c05 in the c04 slot
              (Z1-r2 c04 is a THIGH-CUT, REJECTED; turn-1 Z1 c05 is the 12th cell)
  Z2 f193-216: grid-z2-v3 c01-c12 on 2s — FRESH, PASS 12/12
  Z3 f217-240: grid-z3-v3 c01-c12 on 2s — FRESH, PASS 12/12
  C f241-276: grid-c c01-c12 on 3s (Grid C zombie motion, ending) — KEEP
  Hold f277-288: grid-c c12, 12f (closing hold, at the 12f limit).
Drawings: 110. DPS = 110/12 = 9.17 (structural — B 6, F 8, disclosed).
"""
import os
import subprocess
import hashlib
import sys
import shutil

W = "/home/hatch/workspace/_ozzie-transformation-2d-20261112"
FDIR = "/tmp/ozzie-v3-frames"
OUT = "/tmp/ozzie-transformation-v3.mp4"

def cells(d, names):
    return [os.path.join(W, "cells", d, n + ".png") for n in names]

SEGMENTS = []
SEGMENTS += [(p, 3) for p in cells("grid-a", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 4) for p in cells("grid-b-r2", [f"c{i:02d}" for i in range(7, 13)])]
SEGMENTS += [(p, 2) for p in cells("grid-tq-v3", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 2) for p in cells("grid-e-r2", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 3) for p in cells("grid-f", ["c01", "c02", "c03", "c06", "c09", "c10", "c11", "c12"])]
SEGMENTS += [(p, 3) for p in cells("grid-g", [f"c{i:02d}" for i in range(1, 13)])]
Z1_CELLS = [os.path.join(W, "cells", "grid-z1-r2", n + ".png") for n in
            ["c01", "c02", "c03", "c05", "c06", "c07", "c08", "c09", "c10", "c11", "c12"]]
Z1_CELLS.insert(3, os.path.join(W, "cells", "grid-z1-v3", "c05.png"))
SEGMENTS += [(p, 2) for p in Z1_CELLS]
SEGMENTS += [(p, 2) for p in cells("grid-z2-v3", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 2) for p in cells("grid-z3-v3", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(p, 3) for p in cells("grid-c", [f"c{i:02d}" for i in range(1, 13)])]
SEGMENTS += [(os.path.join(W, "cells", "grid-c", "c12.png"), 12)]

TOTAL = sum(n for _, n in SEGMENTS)
assert TOTAL == 288, f"frame map totals {TOTAL}, not 288"

def main():
    missing = [p for p, _ in SEGMENTS if not os.path.exists(p)]
    if missing:
        print(f"MISSING {len(missing)} cells:")
        for p in missing:
            print(f"  {p}")
        sys.exit(2)
    if os.path.exists(FDIR):
        shutil.rmtree(FDIR)
    os.makedirs(FDIR)
    f = 0
    for path, n in SEGMENTS:
        for k in range(n):
            f += 1
            os.symlink(path, os.path.join(FDIR, f"frame-{f:04d}.png"))
    assert f == 288, f"frame count {f}, not 288"
    cmd = ["ffmpeg", "-y", "-framerate", "24", "-i",
           os.path.join(FDIR, "frame-%04d.png"),
           "-c:v", "libx264", "-pix_fmt", "yuv420p", "-crf", "18",
           "-movflags", "+faststart", OUT]
    proc = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.PIPE)
    if proc.returncode != 0:
        print(proc.stderr.decode()[-2000:])
        sys.exit(f"ffmpeg failed rc={proc.returncode}")
    print(f"wrote {f} frames -> {OUT}")
    size = os.path.getsize(OUT)
    sha = hashlib.sha256(open(OUT, "rb").read()).hexdigest()
    probe = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                            "format=duration", "-show_entries", "stream=nb_frames,width,height,r_frame_rate",
                            "-of", "default=noprint_wrappers=1", OUT],
                           capture_output=True, text=True, check=True)
    print(f"size: {size} B  sha256: {sha}")
    print(probe.stdout)

if __name__ == "__main__":
    main()
