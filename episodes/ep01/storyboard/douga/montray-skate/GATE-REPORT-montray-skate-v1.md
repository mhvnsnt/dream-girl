# GATE REPORT — montray-skate-v1.mp4
Scene: Montray Skates the Bowl. 288f / 12.00s / 24fps / 1280×1280 / 20,464,790 B.
sha256: 427f4fea624d01c32bf7a7c18e6b7d3944004b4b1e00e26872910be936978545
Branch: cuts/montray-skate (no merge, no PR).

## GATE 1 — SAFETY: PASS (both rules)
- check_flash.py (proof/montray-skate-v1-safety.json): 7 general flashes total, max 3/s (window 0.54–1.54s — the Beat A window, fixed by the f26–27 lift), longest run 1.042s, red 0/s, peak saturated red 2.61%, worst 1s swing 0.391 @0.58s, mean frame-to-frame delta 0.1594.
- WCAG 2.3.1: PASS. Japan broadcast: PASS. Verdict: PASS.
- Note: max 3/s sits exactly AT the WCAG limit in the one Beat A window — it passes, but there is no margin there. The rest of the clip (Beat C ones, fisheye vortexes, color transitions) never exceeds it.
- Carried fix: frames f26–27 lifted toward grey 0.65 ×0.25 in linear light (the beatsAB-v2 fix). Invisible own-eyes.

## GATE 2 — LIKENESS: PASS
- 8 gate frames read own-eyes (gate/full/v1-f01..f08.png): f2 lip crouch (B&W), f80 mid-push (pink wash), f150 orbit back view, f185 board grab, f210 touchdown grin, f230 roll toward camera, f278 hero close-up grin, f287 final wide.
- Holds across all 8: thick dreads (lighter brown tips), full beard, two gold chains, black cargo pants, wave+star board, deep warm brown skin (never lightened) — including at close range in f278.
- DISCLOSED DEFECTS (carried, not regenerated):
  - f70-equivalent cell (beata-g3 region): top of head/dreads cropped by the frame edge in one Beat A cell (face visible, head top cut). Minor.
  - Beat C grid 1 panel 9: board underside reads red/orange for 1 frame (color drift).
  - Final wide (f287): he reads as standing ON the board after stepping off in the prior beat — minor continuity wobble at wide distance, barely readable.

## GATE 3 — MOVEMENT: PASS
- 178 unique drawings / 12.00s = **14.83 dps overall** (measured from the assembly plan; each cell used once except the two noted holds).
- Per beat: A 12.0 | B 12.0 | C 23.67 (ones) | D 11.67 (see note).
- Beat D is 11.7, not 12.0, because one cell (beatd-g3-09) was dropped for a double-board generation artifact and the hero grin (beatd-g3-08) was held 4f instead. Disclosed plainly — the clip overall is 14.8 dps, the shortfall is one beat, one cell, one stated reason.
- Every sampled frame is a different pose/position. No held slides. Anticipation holds are deliberate (6f at the lip in Beat B grids 2–3 row 1; 6f flipbook hold at Beat D grid 1 row 1).
- Frame-hash unique count (288) is NOT the drawing count — codec noise makes held frames hash differently. The 178 count is by construction from the assembly plan (assemble_full.py asserts 288f total; each cell appears once except the two holds).

## EXCLUDED CELLS (UNUSED — never used, kept on file)
- beatc-g5-10: 1-frame camera-roll inversion pop (him upside down between upright panels).
- beatd-g3-09: double-board generation artifact.
- proof/montray-skate-beatsAB-v1.mp4: WCAG FAIL (4/s), superseded by beatsAB-v2 (PASS).

## TRICK LIST
Push-off from the lip → wall ride → push/crouch into ollie setup → ollie over the coping → airborne apex (orbit) → board grab (indy/melon) → carve/pump the transition → fisheye landing → touchdown with wheel sparks → roll out → nose-pop → foot-brake stop → step off → final grin → wide closing shot.

## TIER (honest, per the V1–V6 system)
V2 — intro/transition/surrounding material. Pre-production (shot plan + frame map) and production (178 drawings, likeness locked, orbit/fisheye/follow-cam/pull-back camera mix) are strong; post-production has no satsuei pass yet, which is the weakest phase. Owner's grade stands over this one.
