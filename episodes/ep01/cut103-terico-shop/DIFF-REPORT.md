# DIFF-REPORT — CUT 103 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Twos: each exposure is 2 frames of the same drawing,
so intra-exposure pairs (f1->f2, f3->f4, ...) are ~0% by design (216).
Drawing changes happen at exposure boundaries (f2->f3, f4->f5, ...): 215
boundaries = 210 real changes + 5 holds. A boundary pair under 0.05% is
a HOLD (same drawing, no new line art) — NOT counted as a drawing.
REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when the line art
itself differs.

Frames decoded: 432 (432 expected)
Intra-exposure pairs ~0%: 216/216 (expected 216; non-zero: 0)
Boundary pairs: 215 (expected 215)
  real drawing changes: 210 (expected 210 = 211 unique - 1)
  holds (boundary ~0%): 5 (expected 5)
Max frame-to-frame mean-luminance jump: 8.73% at f3 (flash bar: <20%)

## Holds (disclosed, boarded — NOT drawings)

- f118 -> f119: 0.000% — hold
- f146 -> f147: 0.002% — hold
- f182 -> f183: 0.000% — hold
- f284 -> f285: 0.001% — hold
- f310 -> f311: 0.000% — hold

## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 24.40 | f5 | 5.86 | f7 | 6.50 |
| f9 | 20.86 | f11 | 22.96 | f13 | 24.51 |
| f15 | 9.49 | f17 | 7.08 | f19 | 6.34 |
| f21 | 6.54 | f23 | 13.88 | f25 | 17.80 |
| f27 | 9.60 | f29 | 23.19 | f31 | 25.40 |
| f33 | 6.74 | f35 | 6.06 | f37 | 7.43 |
| f39 | 15.62 | f41 | 14.05 | f43 | 16.49 |
| f45 | 10.32 | f47 | 14.76 | f49 | 18.56 |
| f51 | 16.38 | f53 | 13.30 | f55 | 21.96 |
| f57 | 12.23 | f59 | 12.62 | f61 | 15.17 |
| f63 | 20.70 | f65 | 8.51 | f67 | 6.80 |
| f69 | 21.12 | f71 | 6.54 | f73 | 17.39 |
| f75 | 9.58 | f77 | 9.51 | f79 | 21.34 |
| f81 | 12.92 | f83 | 6.51 | f85 | 21.31 |
| f87 | 13.50 | f89 | 12.47 | f91 | 9.62 |
| f93 | 23.54 | f95 | 24.02 | f97 | 11.96 |
| f99 | 10.82 | f101 | 20.10 | f103 | 16.04 |
| f105 | 9.22 | f107 | 11.04 | f109 | 23.32 |
| f111 | 25.30 | f113 | 23.98 | f115 | 23.97 |
| f117 | 25.64 | f121 | 19.98 | f123 | 23.36 |
| f125 | 10.00 | f127 | 7.51 | f129 | 9.16 |
| f131 | 13.83 | f133 | 8.89 | f135 | 6.02 |
| f137 | 8.94 | f139 | 13.51 | f141 | 8.00 |
| f143 | 5.13 | f145 | 8.40 | f149 | 24.00 |
| f151 | 14.36 | f153 | 13.80 | f155 | 25.63 |
| f157 | 12.58 | f159 | 15.78 | f161 | 21.46 |
| f163 | 13.64 | f165 | 10.65 | f167 | 13.71 |
| f169 | 11.10 | f171 | 10.61 | f173 | 15.83 |
| f175 | 10.43 | f177 | 5.91 | f179 | 18.58 |
| f181 | 19.00 | f185 | 21.76 | f187 | 12.57 |
| f189 | 10.92 | f191 | 19.65 | f193 | 13.06 |
| f195 | 11.85 | f197 | 18.52 | f199 | 13.33 |
| f201 | 12.85 | f203 | 20.35 | f205 | 15.02 |
| f207 | 11.13 | f209 | 18.30 | f211 | 15.51 |
| f213 | 10.76 | f215 | 20.46 | f217 | 19.91 |
| f219 | 18.63 | f221 | 18.53 | f223 | 13.56 |
| f225 | 9.64 | f227 | 14.85 | f229 | 13.00 |
| f231 | 8.90 | f233 | 12.80 | f235 | 13.31 |
| f237 | 13.51 | f239 | 16.48 | f241 | 8.29 |
| f243 | 10.47 | f245 | 8.75 | f247 | 13.97 |
| f249 | 7.36 | f251 | 10.15 | f253 | 19.07 |
| f255 | 6.33 | f257 | 6.97 | f259 | 12.65 |
| f261 | 7.18 | f263 | 5.05 | f265 | 9.26 |
| f267 | 7.76 | f269 | 10.18 | f271 | 21.71 |
| f273 | 20.95 | f275 | 10.28 | f277 | 9.23 |
| f279 | 21.83 | f281 | 8.40 | f283 | 6.89 |
| f287 | 20.95 | f289 | 12.53 | f291 | 10.86 |
| f293 | 17.20 | f295 | 19.81 | f297 | 12.91 |
| f299 | 7.47 | f301 | 16.87 | f303 | 19.92 |
| f305 | 13.39 | f307 | 5.56 | f309 | 15.98 |
| f313 | 24.64 | f315 | 26.37 | f317 | 3.98 |
| f319 | 5.01 | f321 | 15.83 | f323 | 16.04 |
| f325 | 4.41 | f327 | 7.90 | f329 | 14.55 |
| f331 | 16.86 | f333 | 4.16 | f335 | 4.73 |
| f337 | 17.02 | f339 | 16.34 | f341 | 12.05 |
| f343 | 9.05 | f345 | 10.44 | f347 | 14.11 |
| f349 | 11.05 | f351 | 5.70 | f353 | 11.07 |
| f355 | 13.69 | f357 | 11.03 | f359 | 8.68 |
| f361 | 11.51 | f363 | 22.92 | f365 | 10.85 |
| f367 | 10.68 | f369 | 14.14 | f371 | 15.25 |
| f373 | 12.84 | f375 | 10.65 | f377 | 15.13 |
| f379 | 17.29 | f381 | 12.22 | f383 | 10.91 |
| f385 | 15.88 | f387 | 23.72 | f389 | 10.35 |
| f391 | 5.86 | f393 | 10.78 | f395 | 17.05 |
| f397 | 9.18 | f399 | 4.31 | f401 | 9.77 |
| f403 | 19.76 | f405 | 10.02 | f407 | 5.66 |
| f409 | 11.24 | f411 | 24.00 | f413 | 16.98 |
| f415 | 11.58 | f417 | 10.69 | f419 | 21.08 |
| f421 | 13.55 | f423 | 8.26 | f425 | 16.93 |
| f427 | 21.75 | f429 | 25.76 | f431 | 27.35 |

## Counts

- Unique drawings used in the cut: 211 (FRAME-MAP.md)
- Exposures (slots on twos): 216 = 12.0 exposures/sec
- Unique drawings/sec: 211 / 18.0s = 11.72
- Holds: 5 (K2 4f beat-end settle; b7 c12, b6 c12, b6 c11, b8 c12 phrase/boundary holds)
- Flash check: max luminance jump 8.73% — PASS (<20%)
