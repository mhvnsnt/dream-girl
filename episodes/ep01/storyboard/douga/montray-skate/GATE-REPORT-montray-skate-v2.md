# GATE REPORT — Montray Skateboarding v2 (48fps re-delivery)
Lane: MONTRAY SKATEBOARDING — ROUND 2 FINISHER (quality loop run 8).
Workdir: ~/workspace/_montray-skate-20261112/. Branch: cuts/montray-skate. NO merge, no PR.

## CLIP
- File: proof/montray-skate-v2.mp4
- 576f / 12.00s / 48fps / 1280×1280 / 38,562,870 B
- sha256: 69b8f6e8dca936ce915ad72a887edc59b4737e6409e98847916a85c59b4856f3
- ffprobe verified: h264, 48/1 fps, 576 frames counted, 12.000s, moov present — VALID.
- Assembly: assemble_v2.py --level 13 (streamed, one frame at a time; no buffering).

## DRAWINGS (measured from files, never guessed)
- 511 unique drawings / 12.00s = **42.58 dps overall** (show floor is 42+).
- Per beat: A 120 (40.00 dps) | B 116 (38.67) | C 143 (47.67) | D 132 (44.00).
- Keys 179 + inbetweens 336, minus 4 dropped panels (see below) = 511.
- Holds (deliberate, all named): A every 5th drawing 2f (24); B every 4th of first
  112 drawings 2f (28); C last drawing 2f (beat-boundary transition); D hero grin
  beatd-g3-08 held 4f + 9 even 2f holds. Max hold 4f. No beat under 24 dps.
- Drops (own-eyes, round 1, carried): beatb-v2g4-10/11/12 (ran past end key into
  takeoff), beatb-v2g3-09 (stray floating wave+star graphic on the bowl wall).
- Exclusions (carried from v1): beatc-g5-10 (camera-roll inversion pop),
  beatd-g3-09 original double-board cell (replaced by the parent redraw, installed
  as cells/beatd-g3-09.png; defective original kept in cells/excluded/).

## SATSUEI / COMPOSITING (post phase — this round)
- Grade (uniform, linear light): lin*1.015 + 0.004 lift, warm tint R×1.015 /
  B×0.985, saturation ×1.05 about luma.
- Deflicker leveling (--level 13, new in this round): per-frame gain in linear
  light setting each frame's mean relative luminance to the 13-frame centered
  moving average (±6f, ~0.25s). Gains: min 0.518, max 1.889, mean 1.018;
  159 frames with |gain−1| > 0.1. No drawing, pose, hold, or dps change;
  per-drawing internal contrast preserved (uniform gain).
- Why: the first v2 encode (grade only) FAILED safety at 8 flashes/s — B&W manga
  beats alternate bright/dark compositions drawing-to-drawing, and at 40 dps the
  mean-luminance reversals ≥0.10 stacked to 8/s (v1 passed at 3/s at 12 dps).
  The prescribed dark-cell lift touches only 1 of 30 flashes (diagnostic:
  /tmp/diag_flash.py, checker's own functions) and was NOT run standalone;
  the leveling subsumes it (same linear-light method, all frames).

## GATE 1 — SAFETY (first, must PASS): PASS
- check_flash.py on the final 48fps clip. Full JSON: proof/montray-skate-v2-safety.json.
- General flashes: 7 total (was 30 pre-leveling), max **2/s** (worst window
  2.625–3.625s, Beat A/B boundary), longest run 0.0s.
- Red flashes: 0 total, 0/s. Peak saturated red 0.01%.
- **WCAG 2.3.1 PASS, Japan broadcast PASS, verdict PASS.**
- Margin is BETTER than v1 (v1 was exactly at the 3/s WCAG limit in the Beat A
  window; v2 sits at 2/s — one flash of headroom on WCAG, three on Japan).

## GATE 2 — LIKENESS (own-eyes): PASS
- 10 gate frames viewed: gate/full-v2/v2-f001..f010 (v2 frames 2, 52, 100, 160,
  200, 300, 380, 480, 560, 575).
- All 10 hold the lock: thick dreads with lighter tips, full beard, two gold
  chains (in full-color frames), black cargo pants, wave+star board, deep warm
  brown skin — never lightened. B&W manga beats render skin grey as the
  language requires (same as v1); color beats hold the warm brown.
- The deflicker leveling did NOT wash anything out: f52 (the dark shoe cutaway)
  reads as a clean bright B&W shoe close-up with the star sole; color frames
  stay rich (sunset Beat B/C/D).
- f480/f560: hero grin close-ups — two chains, dreads, beard, skin all locked.

## GATE 3 — MOVEMENT (own-eyes + measured): PASS
- 10 sampled frames = 10 different poses/positions (lip push → shoe cutaway →
  wall ride → crouch → ollie → orbit back view → grab → grin → hero close-up →
  very wide close). No held slides.
- Measured from the decoded file (mean abs frame-to-frame diff, 320px grey):
  511 boundaries show a drawing change (>3.0), with a clean separation from
  hold noise (max 4.27 on one gain-shifted hold copy; smallest real change
  14.21). 511 change boundaries = 510 drawing-to-drawing transitions + 1 hold
  copy whose per-frame deflicker gain differs — exactly the 511-drawing plan.
  Per beat at threshold 2.0: A 122, B 120, C 143, D 135 change boundaries
  (drawing transitions + gain-shifted hold copies).
- Near-repeat panels flagged in round 1 (C grids 2/3 gap starts, A grid 5
  panels 1–3) are still distinct drawings — every consecutive pair differs by
  >14 mean abs diff. No identical-drawings run longer than the named holds.

## NEVER-REGRESS CHECK
- Safety PASS kept — and improved (2/s vs v1's at-limit 3/s). ✓
- Likeness locked (see gate 2). ✓
- Trick list kept (same 511-drawing plan as round 1: push-off → wall ride →
  ollie setup → ollie over coping → airborne apex/orbit → board grab →
  carve/pump → fisheye landing → touchdown sparks → roll out → nose-pop →
  foot-brake stop → step off → final grin → wide close). ✓
- No beat under 24 dps (lowest is B at 38.67). ✓
- Deliberate holds ≤6f only (max 4f, named above). ✓

## DISCLOSED DEFECTS (carried from v1 / round 1, not regenerated)
- beatc-g1-09: board underside reads red/orange in one frame (1 frame at 48fps).
  Two color-correct attempts in round 1 made it worse; original carried.
- Beat D final wide (f575): reads as standing ON the board after stepping off —
  barely readable at wide distance.
- beata-g2-02 (shoe cutaway, v2 f52–53): a deliberate manga cutaway inside the
  push run, not a motion frame. Leveled clean in this round.

## TIER (honest)
- **V3 — the show floor.** All three phases at show level: pre-production locked
  (shot plan), production 42.58 dps with likeness locked and no flicker, post
  composited (satsuei grade + deflicker leveling, safety PASS with margin).
- v1 was V2 (14.83 dps, no satsuei). This round lifts production (dps) and post
  (satsuei) — the two weakest phases named by the loop — using the already-finished
  round-1 material. No claim above V3: V4 needs full secondary motion + clean
  effects consistent across cuts, which is a multi-cut bar, not a single-cut one.

## ROUND NOTE
- This was round 2 of 2 automatic rounds for the Montray skate item (round 1 =
  grids/cells, round 2 = this finisher). The item reached its target tier V3.
  No further automatic round is owed.
