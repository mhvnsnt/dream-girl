# DIFF-REPORT — CUT 110 ROUND 1 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if
both frames show the same drawing (264 pairs, ~0% by design — same still
twice), BOUNDARY if the drawing changes (263 pairs = 264 drawings - 1).
All twos: boundaries fall on odd frames only.
A boundary pair under 0.05% is a NEAR-ZERO change: the drawing IS a
distinct generated drawing (A9 near-identical pause cells), but the line
art barely differs — listed separately, NOT a hold (0 holds in this cut).
REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when the line art
itself differs.

Frames decoded: 528 (528 expected)
Intra-exposure pairs ~0%: 264/264 (non-zero: 0)
Boundary pairs: 263 (expected 263)
  real drawing changes: 263
  near-zero boundaries (<0.05%): 0 (near-identical redraws)
  boundary diff min: 4.094%  mean: 14.34%
Max frame-to-frame mean-luminance jump: 25.82% at f241 (flash bar: <20%)

## Near-zero boundaries (disclosed — distinct drawings, barely different line art)


## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)


## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 27.06 | f5 | 13.38 | f7 | 9.18 |
| f9 | 11.82 | f11 | 17.43 | f13 | 12.97 |
| f15 | 10.55 | f17 | 11.95 | f19 | 17.41 |
| f21 | 13.75 | f23 | 11.24 | f25 | 11.55 |
| f27 | 21.61 | f29 | 8.47 | f31 | 11.30 |
| f33 | 14.85 | f35 | 13.12 | f37 | 8.28 |
| f39 | 10.91 | f41 | 15.19 | f43 | 12.83 |
| f45 | 10.08 | f47 | 11.07 | f49 | 19.55 |
| f51 | 8.60 | f53 | 4.09 | f55 | 8.61 |
| f57 | 11.64 | f59 | 8.59 | f61 | 4.53 |
| f63 | 8.04 | f65 | 11.77 | f67 | 8.68 |
| f69 | 4.16 | f71 | 7.53 | f73 | 21.54 |
| f75 | 9.36 | f77 | 7.06 | f79 | 8.88 |
| f81 | 13.11 | f83 | 9.42 | f85 | 7.36 |
| f87 | 9.21 | f89 | 13.25 | f91 | 9.06 |
| f93 | 8.36 | f95 | 8.62 | f97 | 24.08 |
| f99 | 13.32 | f101 | 11.42 | f103 | 13.52 |
| f105 | 16.96 | f107 | 12.79 | f109 | 12.12 |
| f111 | 13.25 | f113 | 18.10 | f115 | 12.62 |
| f117 | 12.68 | f119 | 12.91 | f121 | 19.42 |
| f123 | 10.49 | f125 | 5.91 | f127 | 12.03 |
| f129 | 15.31 | f131 | 12.24 | f133 | 11.15 |
| f135 | 13.28 | f137 | 16.02 | f139 | 12.06 |
| f141 | 8.86 | f143 | 11.61 | f145 | 17.33 |
| f147 | 11.91 | f149 | 10.01 | f151 | 11.98 |
| f153 | 15.28 | f155 | 11.27 | f157 | 11.25 |
| f159 | 11.69 | f161 | 14.43 | f163 | 11.76 |
| f165 | 11.28 | f167 | 9.45 | f169 | 18.90 |
| f171 | 12.61 | f173 | 9.64 | f175 | 11.96 |
| f177 | 18.27 | f179 | 14.63 | f181 | 10.50 |
| f183 | 11.37 | f185 | 16.09 | f187 | 11.30 |
| f189 | 11.19 | f191 | 13.54 | f193 | 21.07 |
| f195 | 10.25 | f197 | 6.84 | f199 | 9.97 |
| f201 | 12.41 | f203 | 10.64 | f205 | 7.05 |
| f207 | 9.71 | f209 | 13.09 | f211 | 10.85 |
| f213 | 6.28 | f215 | 9.04 | f217 | 15.30 |
| f219 | 10.08 | f221 | 5.67 | f223 | 9.65 |
| f225 | 13.26 | f227 | 10.50 | f229 | 5.84 |
| f231 | 10.05 | f233 | 13.26 | f235 | 10.07 |
| f237 | 5.35 | f239 | 9.71 | f241 | 41.19 |
| f243 | 24.00 | f245 | 11.75 | f247 | 12.74 |
| f249 | 17.53 | f251 | 8.57 | f253 | 19.01 |
| f255 | 14.35 | f257 | 13.08 | f259 | 16.32 |
| f261 | 27.78 | f263 | 22.33 | f265 | 31.48 |
| f267 | 21.94 | f269 | 20.32 | f271 | 17.93 |
| f273 | 20.80 | f275 | 14.93 | f277 | 21.60 |
| f279 | 27.40 | f281 | 9.80 | f283 | 16.02 |
| f285 | 17.12 | f287 | 40.99 | f289 | 19.49 |
| f291 | 9.97 | f293 | 15.61 | f295 | 16.13 |
| f297 | 31.62 | f299 | 21.85 | f301 | 20.96 |
| f303 | 17.08 | f305 | 29.29 | f307 | 23.65 |
| f309 | 12.61 | f311 | 27.22 | f313 | 20.71 |
| f315 | 31.06 | f317 | 24.23 | f319 | 21.34 |
| f321 | 21.71 | f323 | 39.94 | f325 | 11.20 |
| f327 | 14.67 | f329 | 6.81 | f331 | 16.67 |
| f333 | 12.66 | f335 | 12.97 | f337 | 27.36 |
| f339 | 42.48 | f341 | 29.49 | f343 | 20.65 |
| f345 | 21.75 | f347 | 23.51 | f349 | 31.44 |
| f351 | 13.53 | f353 | 17.37 | f355 | 18.07 |
| f357 | 22.61 | f359 | 14.24 | f361 | 16.27 |
| f363 | 13.49 | f365 | 11.75 | f367 | 19.20 |
| f369 | 15.94 | f371 | 29.23 | f373 | 26.80 |
| f375 | 20.34 | f377 | 26.83 | f379 | 30.85 |
| f381 | 38.47 | f383 | 20.77 | f385 | 44.08 |
| f387 | 26.79 | f389 | 5.83 | f391 | 10.29 |
| f393 | 13.03 | f395 | 9.92 | f397 | 5.53 |
| f399 | 9.69 | f401 | 12.77 | f403 | 10.09 |
| f405 | 6.40 | f407 | 9.03 | f409 | 25.24 |
| f411 | 8.09 | f413 | 5.61 | f415 | 11.62 |
| f417 | 17.17 | f419 | 7.81 | f421 | 6.69 |
| f423 | 11.87 | f425 | 13.95 | f427 | 8.80 |
| f429 | 7.44 | f431 | 12.60 | f433 | 21.66 |
| f435 | 13.69 | f437 | 12.86 | f439 | 13.95 |
| f441 | 16.40 | f443 | 13.96 | f445 | 13.19 |
| f447 | 13.90 | f449 | 14.69 | f451 | 13.81 |
| f453 | 10.18 | f455 | 11.84 | f457 | 19.46 |
| f459 | 10.18 | f461 | 7.95 | f463 | 9.95 |
| f465 | 11.92 | f467 | 10.25 | f469 | 7.35 |
| f471 | 10.63 | f473 | 12.90 | f475 | 9.65 |
| f477 | 9.95 | f479 | 10.56 | f481 | 20.67 |
| f483 | 8.85 | f485 | 6.01 | f487 | 8.21 |
| f489 | 11.96 | f491 | 8.11 | f493 | 6.13 |
| f495 | 6.62 | f497 | 9.99 | f499 | 8.01 |
| f501 | 5.95 | f503 | 7.38 | f505 | 27.07 |
| f507 | 10.33 | f509 | 5.79 | f511 | 9.72 |
| f513 | 11.44 | f515 | 9.66 | f517 | 5.82 |
| f519 | 9.34 | f521 | 13.05 | f523 | 10.20 |
| f525 | 6.08 | f527 | 9.67 |  |  |

## Counts

- Unique drawings used in the cut: 264 (FRAME-MAP.md)
- Exposures (slots): 264 = 12.00 exposures/sec
- Unique drawings/sec: 264 / 22.0s = 12.00
- Holds (4f): 0 (ROUND 1: K2 and b1c07 holds removed; turn completed with b7-r3 c05/c04)
- Near-zero boundaries: 0 (distinct drawings, ~0% diff)
- Flash check: max luminance jump 25.82% — FAIL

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
- A10 v1 c01–c12: ALL 12 UNUSED in ROUND 1 — replaced by a10-r3 (warm brown
  skin, full color). The v1 grid was the near-B&W manga wash with pale skin;
  retained as the before-state.
- A10-r2 c01–c12: ALL 12 UNUSED — first re-gen attempt; warm skin holds but
  the vinyl framing pops (rows 1–2 vinyl half-cut, row 3 full vinyl). r3 won.
- B7 c01–c12: ALL 12 UNUSED — label-turn pool, correct scale, but the label
  drawing is MIRRORED (cross under the viewer-left eye). r3 fixed chirality.
- B7-r2 c01–c12: ALL 12 UNUSED — chirality correct, but the label is drawn too
  large (fills the panel); a 16:9 full-bleed crop would cut the face.
- B7-r3 c01–c03, c06–c12: 10 UNUSED (c04 upright + c05 345deg used). c03 is a
  scribbled/melted face, same failure mode as B1 c03.
Unused-but-generated totals: v1 17 + A10 v1 12 + A10-r2 12 + B7 12 + B7-r2 12
+ B7-r3 10 = 75 cells.
Also: the B grids contain label-redraw drift (the Tammy drawing is a fresh
redraw per grid, anchors hold) and the MS grids show label variants
(ingot emblem / UNFORTUNATELY HUMAN / blank) — see GATE-REPORT.md.
