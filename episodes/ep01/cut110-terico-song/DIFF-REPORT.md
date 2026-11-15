# DIFF-REPORT — CUT 110 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if
both frames show the same drawing (266 pairs, ~0% by design — same still
twice), BOUNDARY if the drawing changes (261 pairs = 262 drawings - 1).
All twos except 2 holds: boundaries fall on odd frames, except the hold
frames f243-f244 (K2) and the b1c07 peak hold, which shift the parity
after f241. A boundary pair under 0.05% is a NEAR-ZERO change: the
drawing IS a distinct generated drawing, but the line art barely differs
— listed separately, NOT a hold (2 holds in this cut, both Beat B).
REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when the line art
itself differs.

Frames decoded: 528 (528 expected)
Intra-exposure pairs ~0%: 266/266 (non-zero: 0)
Boundary pairs: 261 (expected 261)
  real drawing changes: 261
  near-zero boundaries (<0.05%): 0 (near-identical redraws)
  boundary diff min: 3.476%  mean: 14.73%
Max frame-to-frame mean-luminance jump: 37.88% at f241 (flash bar: <20%)

## Near-zero boundaries (disclosed — distinct drawings, barely different line art)


## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)


## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 28.25 | f5 | 14.67 | f7 | 9.19 |
| f9 | 12.25 | f11 | 19.33 | f13 | 14.67 |
| f15 | 10.78 | f17 | 12.28 | f19 | 19.05 |
| f21 | 15.15 | f23 | 11.83 | f25 | 12.01 |
| f27 | 22.82 | f29 | 8.84 | f31 | 11.70 |
| f33 | 17.40 | f35 | 14.27 | f37 | 8.84 |
| f39 | 11.42 | f41 | 17.18 | f43 | 14.32 |
| f45 | 10.05 | f47 | 11.58 | f49 | 21.98 |
| f51 | 10.04 | f53 | 4.26 | f55 | 9.45 |
| f57 | 13.96 | f59 | 10.30 | f61 | 4.62 |
| f63 | 9.18 | f65 | 13.27 | f67 | 9.76 |
| f69 | 4.15 | f71 | 8.18 | f73 | 24.23 |
| f75 | 11.47 | f77 | 6.69 | f79 | 9.68 |
| f81 | 16.69 | f83 | 11.51 | f85 | 7.01 |
| f87 | 10.13 | f89 | 15.93 | f91 | 11.13 |
| f93 | 7.93 | f95 | 9.35 | f97 | 26.25 |
| f99 | 13.77 | f101 | 10.78 | f103 | 14.82 |
| f105 | 18.78 | f107 | 13.56 | f109 | 11.67 |
| f111 | 13.98 | f113 | 19.92 | f115 | 13.50 |
| f117 | 12.66 | f119 | 13.84 | f121 | 21.85 |
| f123 | 11.53 | f125 | 5.22 | f127 | 13.81 |
| f129 | 17.82 | f131 | 13.23 | f133 | 9.70 |
| f135 | 14.72 | f137 | 19.63 | f139 | 12.79 |
| f141 | 7.85 | f143 | 12.38 | f145 | 20.34 |
| f147 | 13.45 | f149 | 9.54 | f151 | 12.90 |
| f153 | 17.47 | f155 | 12.76 | f157 | 10.79 |
| f159 | 12.23 | f161 | 16.82 | f163 | 13.46 |
| f165 | 10.86 | f167 | 10.31 | f169 | 21.81 |
| f171 | 14.24 | f173 | 9.34 | f175 | 12.39 |
| f177 | 20.99 | f179 | 15.94 | f181 | 10.19 |
| f183 | 11.49 | f185 | 18.34 | f187 | 12.82 |
| f189 | 10.83 | f191 | 13.30 | f193 | 23.86 |
| f195 | 11.99 | f197 | 6.46 | f199 | 10.64 |
| f201 | 15.15 | f203 | 12.07 | f205 | 6.46 |
| f207 | 10.18 | f209 | 15.55 | f211 | 12.37 |
| f213 | 6.17 | f215 | 9.85 | f217 | 26.63 |
| f219 | 12.34 | f221 | 15.46 | f223 | 19.97 |
| f225 | 18.65 | f227 | 11.84 | f229 | 14.00 |
| f231 | 20.14 | f233 | 18.54 | f235 | 16.86 |
| f237 | 16.00 | f239 | 19.71 | f241 | 48.24 |
| f245 | 43.37 | f247 | 8.93 | f249 | 9.21 |
| f251 | 14.93 | f253 | 10.04 | f255 | 14.15 |
| f257 | 9.76 | f259 | 8.75 | f261 | 10.89 |
| f263 | 32.81 | f265 | 24.57 | f267 | 29.99 |
| f269 | 18.65 | f271 | 17.75 | f273 | 15.11 |
| f275 | 20.98 | f277 | 13.27 | f279 | 18.99 |
| f281 | 28.09 | f283 | 9.33 | f285 | 14.79 |
| f287 | 15.30 | f289 | 44.68 | f291 | 13.83 |
| f293 | 5.98 | f295 | 10.49 | f297 | 10.57 |
| f299 | 34.30 | f301 | 21.31 | f303 | 17.17 |
| f305 | 14.81 | f307 | 29.50 | f309 | 22.92 |
| f311 | 10.19 | f313 | 24.44 | f315 | 13.32 |
| f317 | 26.23 | f319 | 23.72 | f321 | 21.03 |
| f323 | 19.80 | f325 | 39.91 | f329 | 7.74 |
| f331 | 12.02 | f333 | 3.48 | f335 | 9.33 |
| f337 | 7.91 | f339 | 8.03 | f341 | 29.37 |
| f343 | 35.56 | f345 | 27.53 | f347 | 10.62 |
| f349 | 15.43 | f351 | 19.87 | f353 | 31.68 |
| f355 | 11.82 | f357 | 12.12 | f359 | 15.36 |
| f361 | 23.47 | f363 | 9.81 | f365 | 13.13 |
| f367 | 8.47 | f369 | 10.49 | f371 | 17.13 |
| f373 | 9.83 | f375 | 28.64 | f377 | 26.22 |
| f379 | 19.08 | f381 | 29.41 | f383 | 33.70 |
| f385 | 42.67 | f387 | 28.18 | f389 | 6.09 |
| f391 | 11.08 | f393 | 15.49 | f395 | 11.45 |
| f397 | 5.69 | f399 | 10.63 | f401 | 14.54 |
| f403 | 11.27 | f405 | 6.47 | f407 | 9.56 |
| f409 | 27.65 | f411 | 8.18 | f413 | 5.18 |
| f415 | 11.44 | f417 | 16.49 | f419 | 7.60 |
| f421 | 6.04 | f423 | 12.10 | f425 | 14.62 |
| f427 | 8.45 | f429 | 6.84 | f431 | 12.54 |
| f433 | 22.64 | f435 | 14.47 | f437 | 14.20 |
| f439 | 14.67 | f441 | 16.39 | f443 | 14.53 |
| f445 | 13.95 | f447 | 14.22 | f449 | 15.50 |
| f451 | 14.75 | f453 | 10.54 | f455 | 12.18 |
| f457 | 20.85 | f459 | 11.81 | f461 | 7.50 |
| f463 | 10.82 | f465 | 14.39 | f467 | 11.68 |
| f469 | 6.86 | f471 | 11.37 | f473 | 15.12 |
| f475 | 11.20 | f477 | 9.05 | f479 | 11.39 |
| f481 | 23.95 | f483 | 11.24 | f485 | 6.13 |
| f487 | 9.37 | f489 | 16.56 | f491 | 10.69 |
| f493 | 6.37 | f495 | 7.46 | f497 | 13.99 |
| f499 | 10.36 | f501 | 6.13 | f503 | 8.01 |
| f505 | 28.26 | f507 | 11.59 | f509 | 5.99 |
| f511 | 10.18 | f513 | 13.35 | f515 | 11.07 |
| f517 | 5.82 | f519 | 10.43 | f521 | 14.51 |
| f523 | 11.14 | f525 | 5.85 | f527 | 10.00 |

## Counts

- Unique drawings used in the cut: 262 (FRAME-MAP.md)
- Exposures (slots): 264 = 12.00 exposures/sec
- Unique drawings/sec: 262 / 22.0s = 11.91
- Holds (4f): 2 (K2 beat-start f241-244; b1c07 upside-down peak)
- Near-zero boundaries: 0 (distinct drawings, ~0% diff)
- Flash check: max luminance jump 37.88% — FAIL

## Flash check — read (the two >20% jumps are beat-boundary steps, not a strobe)

- f241: 37.88% — a10 c12 (pale near-B&W wash MS) -> K2 (black vinyl CU).
  This is the konte's CUTAWAY INSERT: a deliberate editorial cut from MS to
  CU, not a flash inside a shot. Own-eyes: the cut reads as a cut.
- f245: 22.76% — K2 (full-bleed key) -> b1 c01 (first cell, fit-in-1080 with
  blurred surround). A one-time reframing step as Beat B settles from the
  key into the douga cells. Own-eyes: the vinyl shrinks and the paper border
  appears once, then the framing is steady for the rest of the beat.
- Every other pair is <20% (next: 18.84% at f343, 18.62% at f409). There is
  NO alternating bright/dark pattern anywhere — no strobe. The strict bar
  still fails at the two beat-boundary steps above, and that failure is
  carried honestly into the tier (V3, not V4). Fixing f245 by shrinking K2
  to cell framing was considered and rejected: K2 full-bleed is the cut's
  money shot and the CU's impact would drop; the step is disclosed instead.

## Unused / rejected cells (SHOW-HIM-EVERYTHING — retained, not discarded)

All source grids are staged in grids/; cropped cells in
drawings/douga/cells/. The following cells were generated, eye-gated,
and NOT used in the cut — listed here with an honest read so the owner
sees what was rejected and why:

- A1 v1 c01–c12: ALL 12 UNUSED — pale/grey washed skin, fails the skin-tone
  lock (the first A1 grid). Retained; the r2 grid replaced it.
- A2 c01: UNUSED — angry/shouting face, furrowed brow; wrong for the warm host
  line (same failure mode as CUT 103 B4).
- B1 c03: UNUSED — scribbled/melted face at the ~90deg turn.
- B2 c05: UNUSED — scribbled face.
- B4 c12: UNUSED — scribbled upside-down face.
- C1 c01: SPARE (K3 is the beat-start key at f385). Clean soft smile.
Unused-but-generated totals: A1-v1 12 + A2 1 + B 3 + C1 1 = 17 cells.
Also: the B grids contain label-redraw drift (the Tammy drawing is a fresh
redraw per grid, anchors hold) and the MS grids show label variants
(ingot emblem / UNFORTUNATELY HUMAN / blank) — see GATE-REPORT.md.
