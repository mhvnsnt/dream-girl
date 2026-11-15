# CUT 112 — PROVENANCE

## Generation
- All drawings: built-in media generation (media.generate_image), 2026-11-15.
- Keys K1/K2/K3: all PASS, all slotted (K1 f001 phone CU, K2 f289 tilt-start,
  K3 f433 face-start). K1 caption "death sonata" + count 1,000 legible; K2
  count 1,144 legible; K3 face in phone light, front-on.
- Grids: 26 grid files (A1–A15 + A2-r2 + A6-r2, B1–B7, C1–C2), all eye-gated.
  285 cells cropped by even division (12px inset) — gutter-blackness detection
  fails on Ozzie's black clothing (CUT 111 precedent), so even division is the
  method. Layouts per-grid (rows, cols) from own-eyes viewing: 4x2 grids
  (A2-v1, A3, A4, A7, A8, A11, A12, A15), 4x4 grids (B2, B5), 3x3 grid (B3).
- Top-ups: A13 (1,030–1,041) supersedes A4; A14 (1,076–1,087); A15 (1,144–1,153).
  A2-r2 supersedes A2-v1; A6-v1 kept over A6-r2 (r2 scrambled worse).
- Re-rolls: A2-r2 and A6-r2 only. Re-rolls do NOT fix the count tick (see below).

## Horde
- Attempt 1 (K1 key): SUBMIT HTTP 403 KudosUpfront ("requires 30.92 kudos").
  One real attempt recorded; built-in route per route-switching law. NOT chased.

## The count tick (digit drift)
- SYSTEMATIC FINDING (7+ grids): the generator cannot render a clean sequential
  12-number tick. It ticks for the first 3–4 numbers, then stalls, duplicates,
  swaps, or scrambles within the right range. Re-rolls do not fix it.
- Assembled in grid order; the count climbs overall (each grid's range is higher
  than the last) with local stalls/swaps inside grids. Top count is the read;
  bottom count often mismatches or is cut off. Worst step-backs: A3→A13
  (1,035→1,030) and A15→K2 (1,153→1,144, at the reframing boundary).
  Disclosed as digit drift (CUT 106 letter-drift precedent).

## The tilt (stepped)
- The generator will NOT do a smooth progressive tilt — B1/B3 repeat one
  framing, B5 anchored to the K3 ref. The tilt steps: phone CU → phone+chin
  (K2/B1/B3, ~1.6s hold) → phone+chin closer (B2 rows 1–2) → face looking down
  (B2 rows 3–4 / B4 / B6 / B7) → face forward (K3/C1/C2). The reframing lives
  IN the drawings, never a pan over a still (CUT 103 v4 precedent) — but it
  steps rather than glides. No intermediate "phone half out + face half in"
  framing ever landed.
- B5 (16 cells, face forward) was prompted as tilt-mid but came back facing
  camera; reassigned to Beat C as a spare (C1/C2 cover Beat C). B3 r2c2 is a
  tablet-zoom outlier — excluded from slotting.

## Assembly
- fit-within 1920x1080 on black (panels-fill method, same as CUTs 102–111),
  480-frame symlink sequence, ffmpeg libx264 CRF 18, -vsync cfr -r 24,
  exactly 480f / 20.000s.
- Phone blips: synthesized in Python (numpy) — 1200 Hz sine, 0.05s, quick
  decay, f96–288 on threes (65 blips). Stand-in, not a real recording.
- Voice: NONE by design (the post is read, not spoken).

## Canon / references
- Ozzie Blackheart: 5'6" canon, BASE face, deep-brown skin, durag, piercings,
  Cuban chain, black tee. Blood BLACK at all times.
- Tammy on screen: blue hair, off-shoulder knit, drawing tablet, warm brown
  skin, never lightened/slimmed. Caption "death sonata" is her real bio
  (CAST.md, NOT [PH]). She appears PARASOCIALLY only (Bible presence rule).
- Dark-pole lighting: face half in shadow, half in phone light. Far background
  figure ambiguous (Quezada's blue light-body or a streetlight), out of focus.
- Konte: storyboard-e-konte-v1.md ~L1046 (P-033, manga p.11 panel 3, Act 1 button).
