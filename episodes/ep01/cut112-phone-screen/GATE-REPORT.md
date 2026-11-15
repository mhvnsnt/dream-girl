# CUT 112 — GATE REPORT
Dream Girl EP01, CUT 112 — OZZIE, THE PHONE SCREEN (P-033, Act 1 button).
Date: 2026-11-15 ~07:10 CT. Branch: cuts/panels-fill, NO MERGE. Owner verdict owed.

## VERDICT: GATE PASS (self-grade V3 — see tiers below)
The cut is assembled, measured, and eye-gated. It plays as briefed: phone CU
with the like count ticking (1,000 → ~1,153), a stepped tilt up to Ozzie's
face, and his grin in phone light as the Act 1 button. 240 unique drawings,
12.00/sec, 0 holds, flash PASS, 480f / 20.0s verified by ffprobe.

## MEASURED NUMBERS (from files, not guessed)
- Unique drawings: 240 (framemap.validate() OK) — Beat A 144, Beat B 72, Beat C 24.
- Drawings/sec: 240 / 20.0s = 12.00 (floor met exactly).
- Holds: 0 (all twos).
- Video: 1920x1080, 24fps, 480 frames, 20.000s (both silent + SFX mp4s).
- Audio: phone blips f96–288 on threes, 65 blips, synthesized stand-in
  (peak 0.541, blip-window RMS 0.0856). Voice: NONE (the post is read, not spoken).
- Boundary diff: mean 2.19%, median 0.01%, p95 8.09%, max 22.86%.
- Luminance delta: mean 0.38%, max 14.23%.
- Pairs >20%: 2 — f91 (22.63%, A5 phone-CU reframe) and f219 (22.86%, A10
  phone-CU reframe). Both are grid-boundary reframing jumps (phone framing
  changes size/angle between grids), not flashes or errors.
- Beat starts: f289 K2 tilt-start diff 15.59% / lum 10.09% (expected — big
  reframe from phone CU to phone+chin); f433 K3 face-start diff 4.99% / lum
  0.46% (clean).
- Flash (TRUE A-B-A test): PASS — no strobe triples.

## OWN-EYES GATE (12-frame contact sheet, gate/contact-sheet.png)
Frames viewed: f1, f3, f91, f97, f151, f219, f289, f291, f361, f432, f433, f479.
- Beat A: phone CU, Tammy's post legible ("death sonata", @wormugly), count
  ticking on screen (1,000 → 1,048 → 1,075 → 1,109 across the viewed frames).
  Her likeness holds (blue hair, off-shoulder knit, tablet, warm brown skin).
- Beat B: tilt from phone+chin (f289/f291) to face looking down (f361, f432).
  The tilt is STEPPED (see below), not smooth — but the reframing lives in
  the drawings, never a pan over a still.
- Beat C: face forward in phone light, grin arriving (f433) and holding wide
  (f479). The laugh escalation in C1 (rows 2–3) reads as delight; C2 settles
  to a steady wide grin.
- No black frames, no frozen frames, no text garbage, no watermark.

## DISCLOSED DEFECTS (owner judges; none is a gate fail by itself)
1. DIGIT DRIFT (systematic, 7+ grids): the generator cannot render a clean
   sequential 12-number tick. It ticks 3–4 numbers, then stalls, duplicates,
   swaps, or scrambles within the right range. Re-rolls do NOT fix it
   (A6-r2 scrambled worse than A6-v1). The count climbs overall (each grid's
   range is higher than the last) with local stalls/swaps inside grids.
   Boundary tops are near-monotonic; the worst step-backs are A3→A13
   (1,035→1,030) and A15→K2 (1,153→1,144, at the reframing boundary).
   Top count is the read; bottom count often mismatches or is cut off.
   (CUT 106 letter-drift precedent — open owner call, not a gate fail.)
2. STEPPED TILT: no grid ever landed the intermediate "phone half out +
   face half in" framing (B3/B5 both missed it). The tilt steps: phone CU →
   phone+chin (K2/B1/B3, ~1.6s hold) → phone+chin closer (B2 r1–2) →
   face looking down (B2 r3–4 / B4 / B6 / B7) → face forward (K3/C1/C2).
   Real camera move carried by reframing (CUT 103 v4 precedent), but it
   steps rather than glides.
3. HAND POPS: hand visible in most grids, absent in A1/A3/A4/A8/A9/A13/A14
   (screen-only). The hand vanishes for ~1s at A1, ~1.33s at A3+A4, ~1s at
   A9 — a continuity pop at grid boundaries.
4. FRAMING VARIES grid to grid: phone size/angle and pillarboxing shift
   (fit-within-1080 normalizes by height). Worst at f91 (22.63%) and f219
   (22.86%) — grid-boundary reframes. K1's phone is tilted; A1's is upright
   (f1→f3 straightens).
5. TABLET CHIBI drifts BLONDE in A3/A4/A5/A10 (tiny in frame).
6. C1 LAUGH: rows 2–3 escalate from grin to open-mouth laugh (tongue
   visible). Brief said "hold + grin"; the laugh is a stronger delight.
   C2 settles back to a steady wide grin. Owner judges the laugh.
7. C2 ANGLE POP: C2 is 3/4 angle vs C1/K3 front-on — a slight reframing at
   the C1/C2 boundary (f459).
8. B3 r2c2 (tablet-zoom) EXCLUDED; B5 (16 face-forward cells) NOT slotted
   (spare — C1/C2 cover Beat C).
9. SFX is a synthesized stand-in (65 blips); no real phone-blip recording.
   No voice in this cut by design (the post is read, not spoken).

## SELF-GRADE: V3
Reasoning: 12.00/sec exactly (floor met, no margin); the count ticks with
drift (not clean); the tilt steps (not smooth); hand pops + framing jumps at
grid boundaries. The cut is watchable and true to the brief's beats, but it
is not V4 (which would need a clean tick, a smooth tilt, and locked framing).
The quality loop tiers V2 on measured numbers — standing mismatch, owner call.

## FILES
- assembly/cut112-phone-screen-silent.mp4 (gitignored — NOT on branch)
- assembly/cut112-phone-screen-sfx.mp4 (deliverable)
- assembly/blips-f96-288.wav
- framemap.py (240 drawings, validated) + timesheet.csv (240 rows)
- gate/contact-sheet.png (12-frame own-eyes check)
- cells/ (285 cells cropped; 240 slotted, 45 spare)
