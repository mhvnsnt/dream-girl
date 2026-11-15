# DIFF-REPORT — CUT 109 (measured from the delivered mp4)

Method: mp4 decoded to 320x180 grayscale; mean |pixel diff| (%) between
consecutive frames. Ground truth from timesheet.csv: a pair is INTRA if
both frames show the same drawing (216 pairs, ~0% by design — same still
twice), BOUNDARY if the drawing changes (215 pairs = 216 drawings - 1).
All twos: boundaries fall on odd frames only.
A boundary pair under 0.05% is a NEAR-ZERO change: the drawing IS a
distinct generated drawing (A9 near-identical pause cells), but the line
art barely differs — listed separately, NOT a hold (0 holds in this cut).
REAL-DRAWINGS-AND-LIKENESS-LAW: a drawing counts only when the line art
itself differs.

Frames decoded: 432 (432 expected)
Intra-exposure pairs ~0%: 216/216 (non-zero: 0)
Boundary pairs: 215 (expected 215)
  real drawing changes: 215
  near-zero boundaries (<0.05%): 0 (A9 pause cells)
  boundary diff min: 4.805%  mean: 15.06%
Max frame-to-frame mean-luminance jump: 16.44% at f205 (flash bar: <20%)

## Near-zero boundaries (disclosed — distinct drawings, barely different line art)


## Intra-exposure pairs that are NOT ~0% (should be none — same still twice)


## Boundary drawing-change pairs (f_{i-1} -> f_i, mean diff %)

| frame | diff % | frame | diff % | frame | diff % |
|---|---|---|---|---|---|
| f3 | 24.50 | f5 | 13.37 | f7 | 15.78 |
| f9 | 12.88 | f11 | 12.02 | f13 | 16.15 |
| f15 | 13.76 | f17 | 11.90 | f19 | 17.39 |
| f21 | 15.10 | f23 | 15.20 | f25 | 20.72 |
| f27 | 8.93 | f29 | 9.18 | f31 | 13.87 |
| f33 | 11.22 | f35 | 12.95 | f37 | 15.35 |
| f39 | 12.22 | f41 | 13.26 | f43 | 16.11 |
| f45 | 11.50 | f47 | 12.79 | f49 | 20.76 |
| f51 | 16.65 | f53 | 14.09 | f55 | 17.29 |
| f57 | 11.44 | f59 | 13.27 | f61 | 15.11 |
| f63 | 10.86 | f65 | 17.76 | f67 | 10.17 |
| f69 | 17.73 | f71 | 23.96 | f73 | 11.92 |
| f75 | 14.11 | f77 | 19.09 | f79 | 14.12 |
| f81 | 13.12 | f83 | 16.67 | f85 | 13.23 |
| f87 | 13.74 | f89 | 18.00 | f91 | 14.52 |
| f93 | 19.39 | f95 | 29.64 | f97 | 21.83 |
| f99 | 18.15 | f101 | 20.89 | f103 | 17.66 |
| f105 | 20.21 | f107 | 18.74 | f109 | 21.45 |
| f111 | 20.68 | f113 | 14.61 | f115 | 13.11 |
| f117 | 19.29 | f119 | 23.69 | f121 | 13.64 |
| f123 | 13.94 | f125 | 22.90 | f127 | 16.72 |
| f129 | 18.93 | f131 | 20.93 | f133 | 14.14 |
| f135 | 19.62 | f137 | 20.97 | f139 | 19.85 |
| f141 | 18.88 | f143 | 22.12 | f145 | 8.87 |
| f147 | 4.80 | f149 | 8.65 | f151 | 15.51 |
| f153 | 8.88 | f155 | 6.32 | f157 | 11.68 |
| f159 | 16.06 | f161 | 10.33 | f163 | 7.94 |
| f165 | 16.32 | f167 | 25.63 | f169 | 13.59 |
| f171 | 10.47 | f173 | 11.16 | f175 | 11.45 |
| f177 | 10.95 | f179 | 11.95 | f181 | 10.92 |
| f183 | 15.45 | f185 | 16.71 | f187 | 11.94 |
| f189 | 14.90 | f191 | 19.89 | f193 | 14.35 |
| f195 | 11.68 | f197 | 13.69 | f199 | 15.03 |
| f201 | 12.91 | f203 | 11.48 | f205 | 34.12 |
| f207 | 17.22 | f209 | 10.53 | f211 | 19.10 |
| f213 | 13.59 | f215 | 11.36 | f217 | 12.44 |
| f219 | 18.29 | f221 | 16.96 | f223 | 12.73 |
| f225 | 11.98 | f227 | 20.21 | f229 | 28.15 |
| f231 | 10.57 | f233 | 10.01 | f235 | 24.65 |
| f237 | 24.24 | f239 | 19.58 | f241 | 15.82 |
| f243 | 15.63 | f245 | 21.72 | f247 | 22.59 |
| f249 | 18.91 | f251 | 16.99 | f253 | 26.50 |
| f255 | 12.40 | f257 | 11.29 | f259 | 14.66 |
| f261 | 11.71 | f263 | 10.06 | f265 | 14.55 |
| f267 | 12.19 | f269 | 11.04 | f271 | 15.22 |
| f273 | 13.01 | f275 | 10.74 | f277 | 24.18 |
| f279 | 15.61 | f281 | 10.90 | f283 | 14.97 |
| f285 | 9.46 | f287 | 10.40 | f289 | 24.44 |
| f291 | 22.26 | f293 | 10.86 | f295 | 10.40 |
| f297 | 14.33 | f299 | 11.06 | f301 | 8.14 |
| f303 | 12.34 | f305 | 13.14 | f307 | 11.84 |
| f309 | 17.98 | f311 | 16.91 | f313 | 16.90 |
| f315 | 21.94 | f317 | 12.18 | f319 | 7.68 |
| f321 | 9.60 | f323 | 16.17 | f325 | 26.98 |
| f327 | 26.56 | f329 | 11.53 | f331 | 12.86 |
| f333 | 16.00 | f335 | 11.83 | f337 | 12.13 |
| f339 | 16.18 | f341 | 14.03 | f343 | 12.73 |
| f345 | 17.60 | f347 | 15.32 | f349 | 15.95 |
| f351 | 19.39 | f353 | 10.86 | f355 | 9.62 |
| f357 | 15.46 | f359 | 10.95 | f361 | 9.97 |
| f363 | 13.68 | f365 | 10.22 | f367 | 9.69 |
| f369 | 11.68 | f371 | 11.43 | f373 | 21.52 |
| f375 | 13.77 | f377 | 14.04 | f379 | 15.50 |
| f381 | 15.61 | f383 | 15.08 | f385 | 23.93 |
| f387 | 16.97 | f389 | 12.17 | f391 | 9.26 |
| f393 | 16.85 | f395 | 13.20 | f397 | 11.57 |
| f399 | 19.49 | f401 | 15.22 | f403 | 14.47 |
| f405 | 21.02 | f407 | 9.92 | f409 | 8.19 |
| f411 | 9.02 | f413 | 10.12 | f415 | 8.80 |
| f417 | 10.63 | f419 | 7.70 | f421 | 7.99 |
| f423 | 12.93 | f425 | 11.09 | f427 | 17.15 |
| f429 | 11.23 | f431 | 21.78 |  |  |

## Counts

- Unique drawings used in the cut: 216 (FRAME-MAP.md)
- Exposures (slots): 216 = 12.00 exposures/sec
- Unique drawings/sec: 216 / 18.0s = 12.00
- Holds (4f): 0
- Near-zero boundaries: 0 (A9 pause cells — distinct drawings, ~0% diff)
- Flash check: max luminance jump 16.44% — PASS (<20%)

## Unused / rejected cells (SHOW-HIM-EVERYTHING — retained, not discarded)

All source grids are staged in grids/; cropped cells in
drawings/douga/cells/. The following cells were generated, eye-gated,
and NOT used in the cut — listed here with an honest read so the owner
sees what was rejected and why:

- A1 c01: spare (replaced by K1 at f1). Clean.
- A3 c09: small pink cursive text "ah" at frame-right (generated text defect).
- A9 c02, c04, c06, c08, c10: pause spares (near-identical to used cells).
- A10 c04: speech bubble "oh!" (generated text defect). A10 c14–c16: spares.
- A13 c07–c12: closed-eye smile settle spares.
- B2 c06–c15: his OWN hand becomes a clawed many-fingered hand reaching at
  camera — the generator merged the shadow-hand onto his hand. NOT the konte
  image (the SHADOW has too many fingers); retained for the owner to see —
  he may love the claw hand, it is simply not slotted as the shadow beat.
- B4 c10: the shadow hand is FLESH-COLORED/pink instead of black (color drift).
- B5 c01–c06: spares (pinkest wash of the B5 grid).
- C2 c12: spare (replaced by K4 at f431). C3 c03–c12: spares.
