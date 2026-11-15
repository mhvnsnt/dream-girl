# CUT 112 — DIFF REPORT
Dream Girl EP01, CUT 112 — OZZIE, THE PHONE SCREEN (P-033).
Date: 2026-11-15 ~07:10 CT. Source: assembly/cut112-phone-screen-silent.mp4
(480 frames, 1920x1080, 24fps). Method: CUT 110 Round 1 (per-consecutive-frame
mean abs diff % + mean luminance delta; TRUE A-B-A flash test).

## SUMMARY
- frames: 480, pairs: 479
- boundary diff %: mean 2.19  median 0.01  p95 8.09  max 22.86
- luminance delta %: mean 0.38  max 14.23
- pairs >20%: 2 -> [(91, 22.63), (219, 22.86)]
- pairs >10%: 19
- drawing-boundary pairs: 239, mean 4.39%, max 22.86% at f219
- boundaries >20%: [(91, 22.63), (219, 22.86)]
- f289 K2 tilt-start: diff 15.59%  lum-delta 10.09%
- f433 K3 face-start: diff 4.99%  lum-delta 0.46%
- true A-B-A strobe triples: none
- flash check: PASS — no strobe pattern
- boundary max pair: f219 22.86%

## READING
- Median boundary diff 0.01% means most drawing-to-drawing steps are tiny
  (the grids repeat near-identical cells) — the motion is concentrated at
  grid boundaries and beat starts, which is the stepped-tilt / grid method.
- The two >20% pairs (f91, f219) are grid-boundary reframing jumps in Beat A
  (A5 and A10 phone-CU grids reframe the phone's size/angle). They are hard
  cuts between drawings, not flashes: the luminance delta at those frames is
  within the overall max (14.23%) and there is no A-B-A return.
- f289 (15.59%) is the tilt-start reframe (phone CU → phone+chin) — expected
  and intended. f433 (4.99%) is a clean face-start.
- No strobe pattern: the TRUE A-B-A test (frame i+2 ≈ frame i while frame i+1
  differs from both, both diffs >10%, return <2%) found zero triples.
