# DIFF-REPORT — CUT 105 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if
both frames show the same drawing (240 pairs, ~0% by design — same still
twice), BOUNDARY if the drawing changes (239 pairs = 240 drawings - 1).
Zero holds in the v2 map — every intra pair is a plain twos repeat.
A boundary pair under 0.05% is a NEAR-ZERO change: the drawing IS a
distinct generated drawing, but the line art barely differs — listed
separately, NOT a hold. REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing
counts only when the line art itself differs.

Frames decoded: 480 (480 expected)
Intra-exposure pairs ~0%: 240/240 (non-zero: 0)
Boundary pairs: 239 (expected 239)
  real drawing changes: 239 (expected 239 - near-zero)
  near-zero boundaries (<0.05%): 0 (quiet scroll/settle cells)
Max frame-to-frame mean-luminance jump: 17.20% at f197 (flash bar: <20%)

## Near-zero boundaries (disclosed — distinct drawings, barely different line art)


## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)


## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 34.51 | f5 | 4.06 | f7 | 10.16 |
| f9 | 14.33 | f11 | 10.33 | f13 | 4.48 |
| f15 | 10.33 | f17 | 14.10 | f19 | 10.40 |
| f21 | 2.99 | f23 | 10.16 | f25 | 26.00 |
| f27 | 6.28 | f29 | 2.89 | f31 | 7.14 |
| f33 | 9.76 | f35 | 6.14 | f37 | 2.74 |
| f39 | 6.94 | f41 | 9.94 | f43 | 6.16 |
| f45 | 2.91 | f47 | 7.04 | f49 | 27.21 |
| f51 | 12.26 | f53 | 7.40 | f55 | 10.55 |
| f57 | 24.55 | f59 | 13.67 | f61 | 9.55 |
| f63 | 10.81 | f65 | 15.29 | f67 | 12.09 |
| f69 | 6.32 | f71 | 11.94 | f73 | 28.48 |
| f75 | 7.97 | f77 | 5.34 | f79 | 8.29 |
| f81 | 10.35 | f83 | 8.62 | f85 | 8.06 |
| f87 | 9.33 | f89 | 11.16 | f91 | 11.91 |
| f93 | 6.28 | f95 | 9.14 | f97 | 34.39 |
| f99 | 12.61 | f101 | 12.68 | f103 | 12.07 |
| f105 | 13.05 | f107 | 7.57 | f109 | 9.38 |
| f111 | 11.41 | f113 | 13.29 | f115 | 10.51 |
| f117 | 8.98 | f119 | 10.80 | f121 | 29.00 |
| f123 | 6.07 | f125 | 2.55 | f127 | 5.78 |
| f129 | 7.71 | f131 | 23.81 | f133 | 6.74 |
| f135 | 3.28 | f137 | 9.57 | f139 | 13.63 |
| f141 | 7.56 | f143 | 3.61 | f145 | 9.27 |
| f147 | 12.14 | f149 | 29.31 | f151 | 7.44 |
| f153 | 2.97 | f155 | 6.25 | f157 | 12.37 |
| f159 | 6.12 | f161 | 5.25 | f163 | 6.07 |
| f165 | 22.69 | f167 | 8.91 | f169 | 3.38 |
| f171 | 9.65 | f173 | 14.95 | f175 | 9.08 |
| f177 | 3.42 | f179 | 10.05 | f181 | 13.84 |
| f183 | 8.17 | f185 | 3.47 | f187 | 10.49 |
| f189 | 26.10 | f191 | 6.87 | f193 | 29.47 |
| f195 | 3.77 | f197 | 35.48 | f199 | 26.25 |
| f201 | 8.39 | f203 | 5.95 | f205 | 6.87 |
| f207 | 28.28 | f209 | 11.69 | f211 | 7.22 |
| f213 | 12.71 | f215 | 17.19 | f217 | 12.08 |
| f219 | 7.04 | f221 | 11.31 | f223 | 15.01 |
| f225 | 11.60 | f227 | 4.34 | f229 | 10.33 |
| f231 | 22.79 | f233 | 7.16 | f235 | 3.31 |
| f237 | 8.71 | f239 | 12.44 | f241 | 8.57 |
| f243 | 4.47 | f245 | 6.60 | f247 | 9.99 |
| f249 | 8.04 | f251 | 3.74 | f253 | 8.84 |
| f255 | 24.50 | f257 | 12.02 | f259 | 13.27 |
| f261 | 11.32 | f263 | 17.76 | f265 | 12.57 |
| f267 | 4.42 | f269 | 10.66 | f271 | 16.46 |
| f273 | 12.95 | f275 | 5.12 | f277 | 10.60 |
| f279 | 21.56 | f281 | 7.87 | f283 | 3.26 |
| f285 | 6.48 | f287 | 11.15 | f289 | 29.90 |
| f291 | 29.65 | f293 | 18.95 | f295 | 6.88 |
| f297 | 14.42 | f299 | 11.28 | f301 | 9.72 |
| f303 | 12.63 | f305 | 16.30 | f307 | 9.21 |
| f309 | 6.10 | f311 | 10.26 | f313 | 19.03 |
| f315 | 8.97 | f317 | 7.61 | f319 | 11.60 |
| f321 | 12.91 | f323 | 9.70 | f325 | 10.48 |
| f327 | 12.08 | f329 | 10.33 | f331 | 9.51 |
| f333 | 9.31 | f335 | 12.94 | f337 | 25.83 |
| f339 | 9.82 | f341 | 5.32 | f343 | 11.99 |
| f345 | 17.03 | f347 | 9.79 | f349 | 6.11 |
| f351 | 11.03 | f353 | 12.36 | f355 | 9.99 |
| f357 | 5.65 | f359 | 10.07 | f361 | 27.50 |
| f363 | 9.77 | f365 | 4.39 | f367 | 7.63 |
| f369 | 16.02 | f371 | 9.94 | f373 | 5.86 |
| f375 | 9.23 | f377 | 12.68 | f379 | 9.69 |
| f381 | 4.98 | f383 | 9.75 | f385 | 26.41 |
| f387 | 8.53 | f389 | 3.20 | f391 | 7.87 |
| f393 | 11.60 | f395 | 8.41 | f397 | 4.03 |
| f399 | 6.48 | f401 | 12.40 | f403 | 10.00 |
| f405 | 5.99 | f407 | 8.25 | f409 | 27.52 |
| f411 | 7.68 | f413 | 5.08 | f415 | 8.98 |
| f417 | 14.52 | f419 | 6.06 | f421 | 6.35 |
| f423 | 9.62 | f425 | 31.05 | f427 | 13.23 |
| f429 | 5.62 | f431 | 8.78 | f433 | 12.88 |
| f435 | 9.51 | f437 | 4.86 | f439 | 8.50 |
| f441 | 12.59 | f443 | 9.52 | f445 | 3.41 |
| f447 | 8.17 | f449 | 34.32 | f451 | 7.95 |
| f453 | 2.99 | f455 | 9.32 | f457 | 25.87 |
| f459 | 7.57 | f461 | 14.18 | f463 | 8.58 |
| f465 | 19.66 | f467 | 8.95 | f469 | 5.72 |
| f471 | 9.13 | f473 | 16.66 | f475 | 10.25 |
| f477 | 8.90 | f479 | 23.92 |  |  |

## Counts

- Unique drawings used in the cut: 240 (FRAME-MAP.md v2)
- Exposures (slots): 240 = 12.00 exposures/sec
- Unique drawings/sec: 240 / 20.0s = 12.00
- Holds: 0
- Near-zero boundaries: 0 (quiet scroll/settle cells — distinct drawings, ~0% diff)
- Flash check: max luminance jump 17.20% — PASS (<20%)

## Unused / rejected cells (SHOW-HIM-EVERYTHING — retained, not discarded)

All source grids are staged in grids/; cropped cells in
drawings/douga/cells/; keys in keys/. The following cells were generated,
eye-gated, and NOT used in the cut — listed here with an honest read so
the owner sees what was rejected and why:

- A5 v1 c01–c12: Ozzie appears to be SMOKING (white smoke puff at his
  mouth in every panel — unboarded prop/action). Fixed by A5-r2.
- A6 c06–c12: phone screen TURNED TOWARD camera with visible screen
  content (a face/photo on the screen) — HARD violation: what he sees is
  NOT shown until CUT 112. Dropped everywhere, never re-slotted.
- B3 c01–c08: Ozzie SITTING on a ledge with the phone dangling from a
  cord — a pose break from the lean (a sudden sit would read as a jump).
- C2 c01–c12: BLACK LIQUID dripping from his mouth in EVERY panel while
  he laughs. The drip IS his canon signature, but for a warm delighted
  daylight laugh it reads horror-coded and changes the tone — spare.
- A1 c01: displaced by K1 (scroll-start key). A7 c12: displaced by K2
  (look-up key). C1 c01–c02: displaced by K3 (grin key) + B6 c06 bridge.
- B6 c07–c12: spare (near-identical wide-grin row). C9 c05–c08: spare
  (near-identical row 2). A10 c03–c12: spare (quiet scroll-settle row).
- K4 (laugh-end key): fresh request FAILED on output write; per runtime
  instruction it is NOT repeated. B4 c12 (wide lean laugh) is the cut end.
