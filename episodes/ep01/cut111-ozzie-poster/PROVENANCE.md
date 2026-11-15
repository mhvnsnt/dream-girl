# CUT 111 — PROVENANCE

## Generation
- All drawings: built-in media generation (media.generate_image), 2026-11-15.
- Keys K2/K3/K4 v1: landed but show the wig+hat poster with NO FACE — eye-shift beat requires
  eyes — retained, never slotted (SHOW-HIM-EVERYTHING).
- Keys K2-r2/K3-r2/K4-r2: re-rolled with the wigged-form real photo attached as the poster's
  printed-face subject + "poster MUST show a face with eyes" + "no text anywhere". All PASS.
- Grids: 23 grids (A1–A10, B1–B4, C1–C2, D1–D7), all eye-gated. 269 cells cropped by even
  division (12px inset) — gutter-blackness detection failed on 9 grids (Ozzie's black clothing
  makes false gutter bands); A8 is 3x3=9 cells, not 12.
- BG plate: generated, eye-gated, REFERENCE ONLY — its poster face is a feminine anime face,
  not the cut's wigged-Dion face. NOT composited into any frame.

## Horde
- Attempt 1 (A1 grid): submitted id 1a24b733-7efa-4041-8860-19877ee62567, Animagine XL 3.1,
  512x512, steps 30, kudos 8.0. Queue 420→317, wait ~592s at the 150s timeout — generation
  never executed. NOT chased, NOT re-issued (brief: Horde gets ONE real attempt).

## K1 — refused, NOT re-issued
- The K1 walk-start key request failed with `integrity_check_failed`. Per the runtime instruction
  it is NOT repeated in any form — not with changed arguments, not through another tool or endpoint.
- The f001 slot is covered by the A1 grid's best cell (a1-c01), per the CUT 105 K4 precedent.
  No K1 image exists. The .json sidecar in keys/ is the failed request's metadata only.

## Assembly
- fit-within 1920x1080 on black (panels-fill method, same as CUTs 102–110), 480-frame symlink
  sequence, ffmpeg libx264 CRF 18, -vsync cfr -r 24, exactly 480f / 20.000s.
- Rustle SFX: synthesized in Python (numpy) — band-passed noise + crinkle envelope, f193–216.
  Stand-in, not a real paper recording.
- VOX-OZZIE: no voice reference exists. Line NOT in the audio. Nothing invented.

## Canon / references
- Ozzie Blackheart: 5'6" canon, BASE face, deep-brown skin, durag, piercings
  (brow x2 / nose bridge x2 / cheek x2 / hoop earring), Cuban chain, black tee, cargo pants.
- Same wall as CUT 105 (continuity refs: CUT 105 K2 key + BG plate, own-eyes checked).
- Evening streetlight. #BEAUWAY poster only — wigged form does NOT appear (Act 2, CUT 205).
- Konte: storyboard-e-konte-v1.md ~L1023 (P-032).
