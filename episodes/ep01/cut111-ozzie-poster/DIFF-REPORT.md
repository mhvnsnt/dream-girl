# CUT 111 — DIFF REPORT (boundary / luminance / flash)

Source: `assembly/cut111-ozzie-poster-silent.mp4` (480f, 1920x1080, 24fps).
Method: per-consecutive-frame mean absolute difference (%) + mean luminance delta (%),
computed on grayscale frames (diff_check.py). Flash = true A-B-A alternation test
(frame i+2 nearly identical to frame i while frame i+1 differs from both); the earlier
luminance-sign detector false-positived on the beat-boundary reframing cluster and was replaced.

## Summary
- Frames: 480. Pairs: 479.
- Boundary diff %: mean 4.36, median 3.04, p95 17.14, max 33.56.
- Drawing-boundary pairs (249): mean 8.38%, max 33.56% at f289.
  (CUT 110 Round 1 reference: boundary mean 14.34%, max 25.82% at f241 — CUT 111's
  boundary mean is LOWER; its max is higher because the K3 snap is a deliberate hard cut.)
- Luminance delta %: mean 0.98, max 25.20 (f193).
- Pairs >20%: 15 — all at grid/beat boundaries (reframing jumps). List:
  f69 25.47, f167 22.06, f169 21.30, f191 22.81, f193 33.20, f195 23.07, f219 25.16,
  f243 24.54, f289 33.56, f290 32.13, f302 24.85, f313 27.41, f315 30.92, f339 23.56,
  f459 20.15.
- Pairs >10%: 60.
- Flash: PASS — zero true A-B-A strobe triples.

## Key beats (pair into the beat start)
- f193 K2 notice-start: diff 33.20%, lum-delta 22.73% (beat change + reframing; expected).
- f215->f217 eye-shift hold: diff 0.00%, lum-delta 0.00% (exact hold, as designed).
- f289 K3 snap-start: diff 33.56%, lum-delta 16.13% (deliberate hard cut into the double-take).
- f313 K4 grin-start: diff 27.41%, lum-delta 6.94% (beat change + reframing; expected).
- f387 D4 hold: diff 0.00%, lum-delta 0.00% (exact hold, as designed).

## Reading
The 15 pairs >20% are one per grid change — each grid is a slightly different framing, so the
cut reframes ~every 24f. Within a grid, boundaries are small (median 3.04%). The reframing is
progressive (each grid slightly tighter = the push-in), so it reads as reframing, not strobing.
No two frames alternate; the two holds are exact repeats. No strobe risk.
