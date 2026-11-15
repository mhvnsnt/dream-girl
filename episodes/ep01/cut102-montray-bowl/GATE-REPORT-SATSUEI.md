# GATE REPORT — CUT 102 SATSUEI (assembly v3) — 2026-11-15
Method: CUT 101 v4 concat route. 264 unique drawings, each held static for its
exposure (twos, Beat E ones) — NO pan/zoom/slide in post, NO interpolation.
Frame: blurred-fill pillarbox (blurred cover fill + sharp cell fit to 1080h),
static composite, not a move. ffmpeg -vsync cfr -r 24.

## FILE (measured, not claimed)
- cut102.mp4 — 1920x1080, h264, 24fps, 480 frames, 20.000s, 27,772,358 bytes
- sha256: 8fa193082452977ba6f637ff086524e1cfd95ecf5cd0d3b153c782845047311a
- ffprobe -count_frames: nb_read_frames=480, duration=20.000000
- Drawings: 264 unique / 20.0s = **13.2 drawings/sec MEASURED** (floor 12 — PASS)

## ASSEMBLY HISTORY (own-eyes gate caught 2 defects, both fixed)
- v1: ffprobe-verified, but gate found G-EF-r2 row-1 cells carried the grid's
  title-header margin (white band + clipped board on f432). Fixed with
  crop_ef.py (measured gutters); c01/c09 re-verified clean at full size.
- v2: f432/f479 fixed, but gate found f097–f110 (G04 c05–c11 spares) running
  tight-MS with the board below frame for 14 frames + a panel-border remnant
  strip (f109). Fixed with G-B-r2b top-up (PASS 12/12, board fully visible);
  c01–c07 → f097–f110. G04 spares retained, DIFF-REPORT updated.
- v3 (this file): re-verified at f97/f103/f109/f111/f432/f479 — steady MS with
  board visible throughout f097–f111, no framing pop, no white band, no
  clipped board. All 8 sampled frames across beats (f1/f48/f97/f195/f241/
  f313/f385/f432/f479) hold likeness: white patched jumpsuit (P-018), open
  top + black cargo (P-019), CHAMPIONS cap ON in every sampled frame, pink
  wave/star board, dreads + short beard, dark skin held, kids cheering.

## SAFETY CHECK — PASS
- No NSFW, no gore, no on-screen text except the canon CHAMPIONS cap.
- Kids are background characters, fully clothed, cheering — no likeness
  locks, nothing sensitive. No strobe/flash pattern (twos exposures are
  standard animation timing, no rapid luminance cuts).

## KNOWN FLAGS (not gate fails — coordinator/owner call)
- F1: spec fx layer asked for drawn motion/speed lines on board roll
  f241–f312 — C-beat cells carry none; roll reads via pose/progression.
  Not hand-added (no PIL composite frames per lane rules).
- F2: G-B-r2b c07 has a ~2px panel-border line at its bottom edge (f109);
  same class as the accepted G04 c06 remnant, visible only on freeze/zoom.
- F3: G18 c11 cap reads "CHAMPION" (missing S) — tiny at cell size, accepted
  in the EF gate report; G10 blank-cap cells were NOT accepted (see below).
- Audio: VOX/SFX are MISSING_CLIP until recorded (pre-pro gap G4) — the mp4
  is picture-only, as specified for this lane.

## VERDICT: LANE-GATE PASS (tier V3/V4 bar for this cut — own-eyes verified)
Cut clears the lane gate. Coordinator/owner verdict still open.
