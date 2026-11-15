# DIFF-REPORT — CUT 104 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if
both frames show the same drawing (257 pairs, ~0% by design — same still
twice), BOUNDARY if the drawing changes (270 pairs = 271 drawings - 1).
The snap on ones (f480-492) + 1f bridge (f479) means boundaries fall on
consecutive frames in Beat D, not just odd frames.
A boundary pair under 0.05% is a NEAR-ZERO change: the drawing IS a
distinct generated drawing (B9/B11 near-identical pause cells), but the
line art barely differs — listed separately, NOT a hold (0 holds in
this cut). REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when
the line art itself differs.

Frames decoded: 528 (528 expected)
Intra-exposure pairs ~0%: 257/257 (non-zero: 0)
Boundary pairs: 270 (expected 270)
  real drawing changes: 270 (expected 270 - near-zero)
  near-zero boundaries (<0.05%): 0 (B9/B11 pause cells)
Max frame-to-frame mean-luminance jump: 10.40% at f27 (flash bar: <20%)

## Near-zero boundaries (disclosed — distinct drawings, barely different line art)


## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)


## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 26.22 | f5 | 9.13 | f7 | 9.40 |
| f9 | 12.33 | f11 | 14.36 | f13 | 12.55 |
| f15 | 8.80 | f17 | 12.93 | f19 | 12.21 |
| f21 | 12.54 | f23 | 10.37 | f25 | 11.46 |
| f27 | 25.76 | f29 | 17.67 | f31 | 14.50 |
| f33 | 18.77 | f35 | 18.06 | f37 | 19.24 |
| f39 | 14.87 | f41 | 15.95 | f43 | 22.13 |
| f45 | 16.86 | f47 | 15.31 | f49 | 21.06 |
| f51 | 23.92 | f53 | 17.73 | f55 | 13.13 |
| f57 | 16.02 | f59 | 10.62 | f61 | 8.26 |
| f63 | 8.54 | f65 | 25.03 | f67 | 11.97 |
| f69 | 5.43 | f71 | 10.83 | f73 | 15.97 |
| f75 | 13.55 | f77 | 5.43 | f79 | 10.56 |
| f81 | 15.20 | f83 | 13.24 | f85 | 8.18 |
| f87 | 10.29 | f89 | 24.97 | f91 | 12.22 |
| f93 | 10.18 | f95 | 11.72 | f97 | 17.32 |
| f99 | 14.83 | f101 | 12.70 | f103 | 13.33 |
| f105 | 16.07 | f107 | 12.43 | f109 | 13.39 |
| f111 | 15.54 | f113 | 25.23 | f115 | 10.70 |
| f117 | 15.01 | f119 | 12.91 | f121 | 29.19 |
| f123 | 30.07 | f125 | 17.20 | f127 | 16.15 |
| f129 | 18.45 | f131 | 20.87 | f133 | 17.68 |
| f135 | 16.39 | f137 | 17.25 | f139 | 21.44 |
| f141 | 22.63 | f143 | 20.05 | f145 | 26.28 |
| f147 | 27.65 | f149 | 16.22 | f151 | 14.28 |
| f153 | 23.23 | f155 | 27.55 | f157 | 17.93 |
| f159 | 17.48 | f161 | 25.76 | f163 | 29.10 |
| f165 | 15.82 | f167 | 17.17 | f169 | 30.10 |
| f171 | 28.37 | f173 | 11.49 | f175 | 10.89 |
| f177 | 12.23 | f179 | 17.81 | f181 | 14.75 |
| f183 | 12.86 | f185 | 13.38 | f187 | 13.74 |
| f189 | 12.50 | f191 | 19.29 | f193 | 20.68 |
| f195 | 24.70 | f197 | 15.67 | f199 | 23.19 |
| f201 | 24.15 | f203 | 18.73 | f205 | 15.99 |
| f207 | 22.86 | f209 | 24.45 | f211 | 18.67 |
| f213 | 18.07 | f215 | 17.30 | f217 | 14.56 |
| f219 | 28.89 | f221 | 13.94 | f223 | 13.44 |
| f225 | 15.28 | f227 | 16.16 | f229 | 11.36 |
| f231 | 12.87 | f233 | 13.30 | f235 | 26.30 |
| f237 | 21.07 | f239 | 20.82 | f241 | 18.54 |
| f243 | 23.30 | f245 | 25.30 | f247 | 20.52 |
| f249 | 22.34 | f251 | 25.01 | f253 | 16.18 |
| f255 | 14.07 | f257 | 18.84 | f259 | 14.27 |
| f261 | 15.19 | f263 | 20.65 | f265 | 19.68 |
| f267 | 17.20 | f269 | 15.70 | f271 | 24.14 |
| f273 | 11.48 | f275 | 11.46 | f277 | 13.72 |
| f279 | 10.70 | f281 | 10.20 | f283 | 14.59 |
| f285 | 12.91 | f287 | 9.87 | f289 | 20.06 |
| f291 | 11.25 | f293 | 13.01 | f295 | 11.06 |
| f297 | 13.47 | f299 | 11.51 | f301 | 7.81 |
| f303 | 22.18 | f305 | 13.05 | f307 | 13.08 |
| f309 | 15.60 | f311 | 19.62 | f313 | 14.19 |
| f315 | 13.52 | f317 | 16.65 | f319 | 18.45 |
| f321 | 15.15 | f323 | 16.58 | f325 | 18.94 |
| f327 | 24.67 | f329 | 16.99 | f331 | 15.98 |
| f333 | 16.54 | f335 | 17.89 | f337 | 26.16 |
| f339 | 14.28 | f341 | 11.81 | f343 | 16.18 |
| f345 | 19.63 | f347 | 17.32 | f349 | 15.73 |
| f351 | 16.97 | f353 | 22.07 | f355 | 20.79 |
| f357 | 18.61 | f359 | 24.71 | f361 | 28.68 |
| f363 | 27.39 | f365 | 13.55 | f367 | 9.26 |
| f369 | 11.64 | f371 | 20.08 | f373 | 15.37 |
| f375 | 20.30 | f377 | 14.02 | f379 | 18.37 |
| f381 | 14.01 | f383 | 11.59 | f385 | 13.88 |
| f387 | 28.73 | f389 | 18.18 | f391 | 15.21 |
| f393 | 20.46 | f395 | 11.26 | f397 | 11.56 |
| f399 | 13.79 | f401 | 15.69 | f403 | 9.57 |
| f405 | 10.32 | f407 | 18.87 | f409 | 29.95 |
| f411 | 12.27 | f413 | 15.58 | f415 | 16.90 |
| f417 | 22.42 | f419 | 15.81 | f421 | 12.49 |
| f423 | 14.01 | f425 | 17.66 | f427 | 14.75 |
| f429 | 12.59 | f431 | 13.11 | f433 | 22.58 |
| f435 | 9.83 | f437 | 12.04 | f439 | 11.84 |
| f441 | 17.12 | f443 | 12.38 | f445 | 12.32 |
| f447 | 12.18 | f449 | 17.95 | f451 | 14.62 |
| f453 | 13.65 | f455 | 12.59 | f457 | 28.02 |
| f459 | 18.83 | f461 | 10.52 | f463 | 13.20 |
| f465 | 16.56 | f467 | 16.42 | f469 | 14.95 |
| f471 | 12.82 | f473 | 15.93 | f475 | 18.91 |
| f477 | 18.71 | f479 | 17.73 | f480 | 21.11 |
| f481 | 20.59 | f482 | 9.06 | f483 | 7.91 |
| f484 | 10.09 | f485 | 11.99 | f486 | 10.74 |
| f487 | 10.62 | f488 | 10.77 | f489 | 16.18 |
| f490 | 18.78 | f491 | 13.63 | f492 | 21.06 |
| f493 | 25.62 | f495 | 12.96 | f497 | 16.23 |
| f499 | 15.12 | f501 | 20.20 | f503 | 15.92 |
| f505 | 16.95 | f507 | 15.25 | f509 | 19.72 |
| f511 | 22.47 | f513 | 21.73 | f515 | 17.69 |
| f517 | 18.62 | f519 | 18.71 | f521 | 20.32 |
| f523 | 19.00 | f525 | 14.67 | f527 | 23.30 |

## Counts

- Unique drawings used in the cut: 271 (FRAME-MAP.md)
- Exposures (slots): 271 = 12.32 exposures/sec
- Unique drawings/sec: 271 / 22.0s = 12.32
- Holds (4f): 0
- Near-zero boundaries: 0 (B9/B11 pause cells — distinct drawings, ~0% diff)
- Flash check: max luminance jump 10.40% — PASS (<20%)

## Unused / rejected cells (SHOW-HIM-EVERYTHING — retained, not discarded)

All source grids are staged in grids/; cropped cells in
drawings/douga/cells/. The following cells were generated, eye-gated,
and NOT used in the cut — listed here with an honest read so the owner
sees what was rejected and why:

- A3 c01–c03: no listeners visible (pink wall only) — the lean beat needs
  the listeners in frame.
- A3 c05–c06: listeners present but the thought bubble VANISHES.
- A5 c12 spare, A6 c05–c12 spare (beat-end spares, clean).
- B2 v1 (whole grid): TWO thought bubbles in every panel + one listener.
  Fixed by B2-r2 (single bubble).
- B5 c09–c12: no thought bubble (c09/c10 no listeners either).
- B6 c03: TWO full money-bag bubbles in one panel (defect).
- B6 c10: reverse shot — Boochie absent, only the listeners' backs.
- B8 c04/c08/c12: back view of Boochie (column-4 pattern).
- B9 c02, c04, c06, c08, c10: pause spares (near-identical to used cells).
- B11 c02, c03, c05, c07, c08, c10, c11: settle spares (near-identical).
- C2 v1 + C2-r2 (whole grids): double bubbles in every panel, finger
  never rises; 2 rounds spent, beat closed without C2.
- C3 c03: no bubble, weakest of the thinking poses.
- D4 c08, c09, c10, c12: settle spares. D4 c11: profile jump at the end.
