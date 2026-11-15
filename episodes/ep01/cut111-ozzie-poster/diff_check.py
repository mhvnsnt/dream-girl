"""CUT 111 gate: boundary + luminance diff + flash check (CUT 110 Round 1 method).
Reads the silent mp4, computes per-consecutive-frame mean abs diff (%) and
mean luminance delta; reports max pairs, boundary stats, and flash risk
(3+ alternating luminance jumps >10% within any 12-frame window).
"""
import subprocess, sys
import numpy as np
import cv2

MP4 = "assembly/cut111-ozzie-poster-silent.mp4"
cap = cv2.VideoCapture(MP4)
n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))
assert n == 480, f"expected 480 frames, got {n}"
prev = None
diffs, lums = [], []
while True:
    ok, fr = cap.read()
    if not ok:
        break
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)
    lums.append(float(g.mean()))
    if prev is not None:
        d = float(np.mean(np.abs(g - prev))) / 255.0 * 100.0
        diffs.append(d)
    prev = g
cap.release()
diffs = np.array(diffs); lums = np.array(lums)
ldelta = np.abs(np.diff(lums)) / 255.0 * 100.0
print(f"frames: {n}, pairs: {len(diffs)}")
print(f"boundary diff %: mean {diffs.mean():.2f}  median {np.median(diffs):.2f}  "
      f"p95 {np.percentile(diffs, 95):.2f}  max {diffs.max():.2f}")
print(f"luminance delta %: mean {ldelta.mean():.2f}  max {ldelta.max():.2f}")
over = [(i + 2, round(float(d), 2)) for i, d in enumerate(diffs) if d > 20]
print(f"pairs >20%: {len(over)} -> {over}")
over10 = [(i + 2, round(float(d), 2)) for i, d in enumerate(diffs) if d > 10]
print(f"pairs >10%: {len(over10)}")
# boundary-specific: a drawing starting at frame f changes the pair (f-1 -> f) = diffs[f-2]
import framemap
starts = sorted(f for f, _ in framemap.DRAWINGS)
bnd = [(f, round(float(diffs[f - 2]), 2)) for f in starts if f >= 2]
bvals = [v for _, v in bnd]
print(f"drawing-boundary pairs: {len(bnd)}, mean {np.mean(bvals):.2f}%, "
      f"max {max(bvals):.2f}% at f{max(bnd, key=lambda x: x[1])[0]}")
print("  boundaries >20%:", [(f, v) for f, v in bnd if v > 20])
# key beats (pair into the beat start = diffs[f-2])
for label, f in [("f193 K2 notice-start", 193), ("f215->f217 eye-shift hold",
                                                 216), ("f289 K3 snap-start", 289),
                 ("f313 K4 grin-start", 313), ("f387 D4 hold", 387)]:
    if 2 <= f <= 480:
        print(f"  {label}: diff {diffs[f - 2]:.2f}%  lum-delta {ldelta[f - 2]:.2f}%")
# flash: TRUE alternation only — frame i+2 nearly identical to frame i while
# frame i+1 differs from both (A-B-A). Streamed, 3 frames held at a time.
cap = cv2.VideoCapture(MP4)
buf = []
flash = []
fi = 0
while True:
    ok, fr = cap.read()
    if not ok:
        break
    fi += 1
    buf.append(cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32))
    if len(buf) > 3:
        buf.pop(0)
    if len(buf) == 3:
        d_ab = float(np.mean(np.abs(buf[1] - buf[0]))) / 255.0 * 100.0
        d_ba = float(np.mean(np.abs(buf[2] - buf[1]))) / 255.0 * 100.0
        d_aa = float(np.mean(np.abs(buf[2] - buf[0]))) / 255.0 * 100.0
        if d_ab > 10 and d_ba > 10 and d_aa < 2.0:
            flash.append((fi - 2, round(d_ab, 1), round(d_ba, 1), round(d_aa, 2)))
cap.release()
print("true A-B-A strobe triples:", flash if flash else "none")
print("flash check:", "FAIL — strobe pattern found" if flash else "PASS — no strobe pattern")
print("boundary max pair:", f"f{int(np.argmax(diffs)) + 2} {diffs.max():.2f}%")
