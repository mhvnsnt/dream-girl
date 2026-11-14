# GATE REPORT — B2 TALK-TURN-POINT (reel 1:32–1:42)
Clip: clips/b2-talk-turn-point.mp4 — 240f / 10.000s @24fps, 1280x1280.
Method: pure douga, 2 grids of 12 (Grid A turn + point raise, Grid B point
hold), 24 drawings x10f = 2.4 dps, Lane D pattern (PIL fit_frame, WHITE
letterbox — the void itself, invisible; frame duplication only; no video
route — video-gen for this piece was BLOCKED by an integrity check, not
repeated; the douga route is the switch). No audio (douga; muted in assembly
per the audio rule anyway).

## SAFETY GATE — PASS (v1 encode)
check_flash.py, exit 0: WCAG 2.3.1 PASS + Japan broadcast PASS.
0 general flashes, 0 red flashes, peakRed 0.29% at f160. Worst 1s luminance
swing 0.124 at 3.25s. Mean frame-to-frame delta 0.0099 (a slow hold — calm).

## LIKENESS GATE (own-eyes, v1 encode, 5 frames) — CONTENT PASS
- t1.0 (A-03): head three-quarter turning to camera, eyes glancing left,
  dreads + silver cuffs, branch mark, septum ring, full neck tattoo with eye.
  White void. PASS.
- t3.0 (A-08): head front, both fists cocked at chest (the readying beat),
  mouth slightly open on a slow breath, pink eye print. PASS.
- t5.0 (A-12): point forming — fist toward camera, index extending, beaded
  bracelet + rings on the right wrist, pink print. PASS.
- t7.0 (B-05): point held, eyes locked on viewer, bracelet + rings, pink
  print, calm face. PASS.
- t9.5 (B-12): final handoff pose — point held at the viewer, calm. PASS.
- No text, no numbers, no subtitles anywhere. Hand fully in frame throughout.
- The performance reads: look left → turn back → cock → point → hold. It is
  a DIFFERENT performance from shot 1 (close-up talking), not a repeat.

## SPLIT DEFECT FOUND IN v1 — FIXED, RE-ASSEMBLED
- The v1 encode carried a thin black frame hairline on SOME frames (t5.0
  right+bottom edges, t7.0 top+right, t9.5 all four edges) — the grids' panel
  outlines surviving the split. It flickered (present on some drawings,
  absent on others), so it read as a defect, not a design.
- Root cause measured: B panels carry their OWN drawn outline ~5-12px inside
  the grid line (top outline run y27-34 vs box edge 22); A's outer bottom
  frame is a dark run y1320-1343 (box edge 1340 + inset 12 still landed
  inside it). Insets were too small.
- Fix: A inset 12 -> 24, B inset 2 -> 14 (measured from the actual dark runs).
  Re-split 24 cells; edge probe (all 4 edges x 24 cells, uniform-dark test):
  NONE — all clean.
- v2 encode (re-assembled from the fixed cells) is the gated clip. Safety +
  likeness re-gated on v2 before assembly (safety re-run required by the gate
  rule even though the cells are the same drawings cropped tighter).

## DISCLOSED NOTES (not hidden)
1. STYLE RAMP: line-art douga in Grid A -> more shaded/rendered in Grid B;
   his face lightens/warms across the 10s (grey-shaded at t1.0, warm brown at
   t9.5). Same ramp as the fill's V->S. Reads as the performance landing.
2. BLUE-GREY DREAD HIGHLIGHT: a few strands carry a faint cool-blue highlight
   in some panels (visible t3.0-t9.5, left side). Reads as shading, not dyed
   tips — the tips stay dark. The lock says "no blue dread tips ever"; this is
   a highlight, not a tip. Owner judges.
3. FOREARM GLYPHS: the pointing hand's finger/back-of-hand marks read as
   invented kanji-like marks — inherited from the reference art, same as
   moment-3 / C-var-1 (owner graded GOOD; the coordinator withdrew the
   forearm-tattoo flag for those). Owner judges.
4. BOTH HANDS COCK (A-07/A-08): planned as right-hand-only; the grid drew
   both fists rising to the chest. Reads as a natural readying beat before the
   point, not a defect.
5. POINT DIRECTION: B2's point is toward-camera (foreshortened fist); the
   fill's opening point is side-point. The handoff is a cut, not a match-cut.
6. 2.4 dps: slow deliberate performance (a turn + a hold). AMV material at the
   same honest tier as Lane D's moments — NOT V5, NOT V4. The owner's grade
   stands.

## VERDICT — B2 v2: PASS
Safety PASS (v2 re-run: 0 flashes, WCAG + Japan) + likeness PASS on all 5
own-eyes re-gate frames (t1.0/t3.0/t5.0/t7.0/t9.5 — hairline GONE on every
edge; the tighter crop did not cut anything: dreads still fit, hand fully in
frame). B2 v2 clip: clips/b2-talk-turn-point.mp4, 240f / 10.000s @24fps,
1280x1280, 3,124,243 B, sha256
2acffbc5bc007fcc1b81ba70fe5af15546d5f1b41e2ece86dded0040b34d83b2.
B2 IS DONE AND GATED. Ready for AMV assembly.
