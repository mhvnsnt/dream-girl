# FRAME MAP — CUT 103 (v1, final)
Dream Girl EP01, CUT 103 — TERICO, THE SHOP. 18.00s, 432 frames, 24fps, 1920x1080.
216 exposures on twos (2f each) + 5 holds (a drawing held 4f instead of 2f = +2f each).
Unique drawings used: 211 (Beat A 59 + Beat B 92 + Beat C 60). Unique generated: 214 (3 spare C6 cells unused).
Cells: drawings/douga/cells/<grid>/cNN.png (432x432, 8px gutter trim). Keys: keys/KN-*.png.
Assembly: one still per unique drawing (1920x1080), ffmpeg concat demuxer, -vsync cfr -r 24.
Keys render full-bleed (3:2 keys center-cropped to 16:9, proportions preserved — NOT squashed).
Cells render 1080x1080 centered over a blurred copy of the same cell (v4 assembly decision).
No interpolation, no zoompan, no re-generation — crop only.

## BEAT A — VINYL LIFT f001–120 (60 slots, 59 drawings + K2 4f hold)
CORRECTED 2026-11-15 (mis-crop fix): A2 + A3 are 3x3 grids (9 true panels each, not 12); A1 c12 is usable (vinyl at chest, not overhead as the mis-crop showed); A5 c11–c12 stay UNUSED (vinyl overhead). A6 (new grid, generated 2026-11-15, PASS 12/12, landscape 4x3) supplies 5 cells, spread by vinyl height. A6 framing is wider (wall lamp top-left, customer browsing shelves) — framing jumps disclosed, vinyl height progresses monotonically.
| Frames | Drawing | Note |
|---|---|---|
| f001–002 | K1-f001-lift-start | vinyl at waist |
| f003–004 | a4 c01 | vinyl flat on counter |
| f005–006 | a4 c02 | vinyl flat on counter |
| f007–008 | a4 c03 | vinyl flat on counter |
| f009–010 | a3 c01 | vinyl flat on counter |
| f011–012 | a6 c01 | vinyl flat on counter, hands on it, eyes down |
| f013–014 | a4 c04 | lifting |
| f015–016 | a4 c05 | lifting |
| f017–018 | a4 c06 | lifting |
| f019–020 | a4 c07 | lifting |
| f021–022 | a4 c08 | waist |
| f023–024 | a1 c01 | waist |
| f025–026 | a1 c02 | waist |
| f027–028 | a1 c03 | waist |
| f029–030 | a6 c04 | waist, big smile |
| f031–032 | a4 c09 | waist→stomach |
| f033–034 | a4 c10 | waist→stomach |
| f035–036 | a4 c11 | waist→stomach |
| f037–038 | a4 c12 | stomach |
| f039–040 | a1 c04 | stomach |
| f041–042 | a1 c05 | stomach |
| f043–044 | a1 c06 | stomach |
| f045–046 | a1 c07 | stomach |
| f047–048 | a1 c08 | stomach |
| f049–050 | a1 c09 | stomach |
| f051–052 | a1 c10 | stomach |
| f053–054 | a1 c11 | lower chest |
| f055–056 | a2 c01 | stomach |
| f057–058 | a2 c02 | stomach |
| f059–060 | a2 c03 | stomach |
| f061–062 | a2 c04 | stomach |
| f063–064 | a5 c01 | stomach |
| f065–066 | a5 c02 | stomach |
| f067–068 | a5 c03 | stomach |
| f069–070 | a2 c05 | stomach→chest |
| f071–072 | a2 c06 | stomach→chest |
| f073–074 | a2 c07 | stomach→chest |
| f075–076 | a2 c08 | stomach→chest |
| f077–078 | a2 c09 | chest |
| f079–080 | a5 c04 | stomach→chest |
| f081–082 | a5 c05 | stomach→chest |
| f083–084 | a5 c06 | stomach→chest |
| f085–086 | a3 c02 | rising→chest |
| f087–088 | a3 c03 | rising→chest |
| f089–090 | a3 c04 | rising→chest |
| f091–092 | a3 c05 | rising→chest |
| f093–094 | a6 c08 | stomach→chest, clean label |
| f095–096 | a5 c07 | chest |
| f097–098 | a5 c08 | chest |
| f099–100 | a5 c09 | chest |
| f101–102 | a3 c06 | chest, proud |
| f103–104 | a3 c07 | chest, proud |
| f105–106 | a3 c08 | chest, proud |
| f107–108 | a3 c09 | chest, proud |
| f109–110 | a1 c12 | chest |
| f111–112 | a6 c10 | chest, clean label |
| f113–114 | a5 c10 | face-height overshoot peak |
| f115–116 | a6 c12 | face-height overshoot, vinyl high beside face |
| f117–120 | K2-f120-vinyl-up (4f HOLD) | beat-end settle |
UNUSED Beat A: a5 c11–c12 (overhead). A6 c02, c03, c05, c06, c07, c09, c11 (7 spare, same arc).

## BEAT B — TALK f121–312 (96 slots, 92 drawings + 4 phrase holds)
Line [PH]: "this one? this one refines you. put it on, you'll hear it." VOX-TERICO warm-deliberate (MISSING_CLIP — voice ref TBD).
| Frames | Drawing | Note |
|---|---|---|
| f121–122 | K3-f121-talk-start | "this—" |
| f123–146 | b7 c01–c12 | "this one?" lean-in emphasis (uniform MS) |
| f147–148 | b7 c12 extra (4f HOLD) | phrase boundary after "this one?" |
| f149–182 | b1 c04, b1 c08, b1 c12, b2 c04, b2 c08, b2 c12, b3 c04, b3 c08, b3 c12, b4 c04, b4 c08, b4 c12, b5 c04, b5 c08, b5 c12, b6 c08, b6 c12 (17 wide) | "this one refines you." wide MS passage |
| f183–184 | b6 c12 extra (4f HOLD) | phrase boundary after "refines you." |
| f185–284 | b1 c01–c03,c05–c07,c09–c11; b2 c01–c03,c05–c07,c09–c11; b3 c01–c03,c05–c07,c09–c11; b4 c01–c03,c07,c09–c11; b5 c01–c03,c05–c07,c09–c11; b6 c04–c07,c09–c11 (50 tight cells) | "put it on, you'll hear it." CU push-in passage |
| f285–286 | b6 c11 extra (4f HOLD) | phrase boundary after "you'll hear it." |
| f287–310 | b8 c01–c12 | closing pause, satisfied smile |
| f311–312 | b8 c12 extra (4f HOLD) | beat-end pause into laugh |
UNUSED Beat B: b4 c05–c06 (angry face), b6 c01–c03 (startled face).

## BEAT C — LAUGH f313–432 (60 slots, 60 drawings)
Laugh f313–384 (boarded); shoulders shake on twos throughout.
| Frames | Drawing | Note |
|---|---|---|
| f313–314 | K4-f313-laugh-start | head back 5°, laugh starts |
| f315–338 | c1r2 c01–c12 | smile → big open laugh |
| f339–362 | c2r2 c01–c12 | full laugh, head back, eyes shut |
| f363–386 | c3 c01–c12 | peak laugh, uniform MS |
| f387–410 | c4 c01–c12 | laugh rolling → easing |
| f411–428 | c6 c01–c09 | laugh settling → warm smile |
| f429–430 | K6-laugh-peak-single | peak laugh single (full-bleed key) |
| f431–432 | K5-f432-laugh-settle | laugh settled, warm smile |
UNUSED Beat C: c6 c10–c12 (3 spare, closest to K5's smile). FAILED, kept for record only: c1 v1 (vinyl vanished + reverse shot), c2 v1 (panel numbers).

## COUNTS (corrected 2026-11-15, mis-crop fix + A6)
- Exposures: 216 (432f / 2f) = 12.0 exposures/sec.
- Unique drawings used: 211 = 11.7 unique/sec. Unique generated: 226 (214 original + A6 12).
- Holds: 5 (K2 4f; b7 c12, b6 c12, b6 c11, b8 c12 at 4f). Holds are anime timing, listed here and in DIFF-REPORT.md, never counted as drawings.
- VOX-TERICO: MISSING_CLIP. SFX: vinyl crackle under talk f121–312 (synthesized, sfx/vinyl-crackle.wav).
