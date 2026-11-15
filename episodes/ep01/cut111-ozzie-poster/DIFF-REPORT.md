# CUT 111 — DIFF REPORT, ROUND 1 (boundary / luminance / flash)

Source: `/var/tmp/cut111-r1/cut111-ozzie-poster-silent.mp4` (480f, 1920x1080, 24fps).
Method: per-consecutive-frame mean absolute difference (%) + mean luminance delta (%),
computed on grayscale frames (diff_check.py). Flash = true A-B-A alternation test
(frame i+2 nearly identical to frame i while frame i+1 differs from both); the earlier
luminance-sign detector false-positived on the beat-boundary reframing cluster and was replaced.

## Summary (measured 2026-11-15 ~15:21 EST, this lane)
- Frames: 480. Pairs: 479.
- Boundary diff %: mean 4.40, median 3.00, p95 16.89, max 33.27.
- Drawing-boundary pairs (249): mean 8.45%, max 33.27% at f289.
  (CUT 110 Round 1 reference: boundary mean 14.34%, max 25.82% at f241 — CUT 111's
  boundary mean is LOWER; its max is higher because the K3 snap is a deliberate hard cut.)
- Luminance delta %: mean 1.00, max 25.90.
- Pairs >20%: 17 — all at drawing/beat boundaries. List:
  f69 26.92, f93 20.47, f167 22.95, f169 22.38, f183 20.23, f191 24.32, f193 33.02,
  f195 23.96, f219 25.59, f243 24.43, f289 33.27, f290 32.06, f302 23.86, f313 27.28,
  f315 31.08, f339 24.66, f459 20.00.
- Pairs >10%: 60.
- Key beats:
  - f193 K2 notice-start: diff 33.02% / lum-delta 22.74%.
  - f215→f216 eye-shift hold: diff 0.00% / lum-delta 0.00%.
  - f289 K3 snap-start: diff 33.27% / lum-delta 16.19%.
  - f313 K4 grin-start: diff 27.28% / lum-delta 8.84%.
  - f387 D4 hold: diff 0.00% / lum-delta 0.00%.
- True A-B-A strobe triples: none. Flash check: PASS — no strobe pattern.
- Boundary max pair: f289 33.27%.

## Full diff_check.py output
```
frames: 480, pairs: 479
boundary diff %: mean 4.40  median 3.00  p95 16.89  max 33.27
luminance delta %: mean 1.00  max 25.90
pairs >20%: 17 -> [(69, 26.92), (93, 20.47), (167, 22.95), (169, 22.38), (183, 20.23), (191, 24.32), (193, 33.02), (195, 23.96), (219, 25.59), (243, 24.43), (289, 33.27), (290, 32.06), (302, 23.86), (313, 27.28), (315, 31.08), (339, 24.66), (459, 20.0)]
pairs >10%: 60
drawing-boundary pairs: 249, mean 8.45%, max 33.27% at f289
  boundaries >20%: [(69, 26.92), (93, 20.47), (167, 22.95), (169, 22.38), (183, 20.23), (191, 24.32), (193, 33.02), (195, 23.96), (219, 25.59), (243, 24.43), (289, 33.27), (290, 32.06), (302, 23.86), (313, 27.28), (315, 31.08), (339, 24.66)]
  f193 K2 notice-start: diff 33.02%  lum-delta 22.74%
  f215->f217 eye-shift hold: diff 0.00%  lum-delta 0.00%
  f289 K3 snap-start: diff 33.27%  lum-delta 16.19%
  f313 K4 grin-start: diff 27.28%  lum-delta 8.84%
  f387 D4 hold: diff 0.00%  lum-delta 0.00%
true A-B-A strobe triples: none
flash check: PASS — no strobe pattern
boundary max pair: f289 33.27%
```

## v1 comparison (for the record — v1 diff report, same method)
- v1: boundary mean 4.36, median 3.04, p95 17.14, max 33.56 at f289; 15 pairs >20%; lum mean 0.98, max 25.20 (f193); flash PASS.
- R1 vs v1: mean +0.04, max −0.29, pairs >20% 15 → 17 (new boundary pairs f219/f243/f302/f315 cluster from the re-slotted poster cells — the poster change itself, expected; all at drawing boundaries, no strobe). No regression: f289 hard cut kept (33.27 vs 33.56), holds kept at 0.00%, flash still PASS.
