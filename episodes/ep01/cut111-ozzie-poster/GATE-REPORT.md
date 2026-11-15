# CUT 111 — GATE REPORT (P-032, Ozzie, The Poster Moves)

**Verdict: GATE PASS — self-grade V3 (panels-fill lane standard).**
**Measured: 250 unique drawings / 20.0s = 12.50 unique/sec (floor 12.00). 480f, 1920x1080, 24fps.**
Weakest phase: SOUND (VOX-OZZIE missing — no voice reference exists; line NOT in audio).
Owner approval: NOT YET (he judges by his eye; this cut is staged, not delivered).

## Files (workdir `~/workspace/_cut111-fill-20261115/assembly/`)
- `cut111-ozzie-poster-silent.mp4` — 17,539,624 B, sha256 d1cbccb65a4ec177314eefc20a6bea646e127d8d9fd1850ecef00c7a3fb17d47
- `cut111-ozzie-poster-sfx.mp4` — 17,570,844 B, sha256 8de27fc8e5852d01b0799bf76c7e6fb19cb2152b82e0469fe7652927bd70e88f
- `rustle-f193-216.wav` — synthesized paper-rustle stand-in (peak 0.43, rustle-window RMS 0.0571)
- Both: 480f, 20.000s, 1920x1080, 24fps, H.264 + (AAC on SFX only).

## Measured (from files, diff_check.py)
- Unique drawings: 250 (A 96 + B 47 + C 24 + D 83). Holds: 2 (f217 b1-r3c3 4f; f387 d3-r4c3 4f).
- Boundary diff: mean 8.38%, max 33.56% at f289 (K3 snap — deliberate hard cut into the double-take).
- Pairs >20%: 15, ALL at grid/beat boundaries (reframing jumps, one per grid change, ~every 24f).
  f69, f167, f169, f191, f193, f195, f219, f243, f289, f290, f302, f313, f315, f339, f459.
- Luminance delta: mean 0.98%, max 25.20% (f193 K2 beat start).
- Flash: PASS — zero true A-B-A strobe triples (the earlier luminance-sign detector false-positived
  on the beat-boundary reframing cluster at f189–f195; corrected to an A-B-A test, which is clean).
- Holds read 0.00% diff (exact repeats, as designed).
- Audio (SFX version): silence 0–8s, rustle 8–9s (RMS 0.0233, peak 0.175), tail to 9.04s, silence after. Silent version has video only.

## Own-eyes (gate/sheet-walk.png + gate/sheet-beats.png)
- Walk (f001–f192): reads — stride alternates, poster drifts across frame, framing tightens (push-in).
  Slowing f169–f192 reads (stride breaks, stopped, looking up).
- Notice (f193–f288): K2-r2 notice-start PASS (stride breaking, poster eyes forward/neutral).
  Unease escalates through B2/B3; frozen stare + head-whip in B4.
- Double-take (f289–f312, ones): K3-r2 snap-start PASS — wide-eyed shock + poster wide eyes locked
  on him; the money shot. C1 speed-lines snap reads.
- Grin (f313–f480): K4-r2 grin-start PASS — big delighted grin, poster eyes on him. Grin breathes
  and settles through D5/D6/D7.
- Poster face: PRESENT with eyes in every key and every grid (the eye-shift beat). No text on any poster.
- Canon: deep-brown skin held; durag + piercings + Cuban chain + black tee + cargo pants throughout.
- Eye shift: poster eyes forward through f214, locked on him from f217 (drawn, 2-frame shift at f215–216).

## Disclosed defects / carry-overs (owner will see these)
1. f067 (A5-r3c4, 2f): background is briefly a DOORWAY/street, not the wall — he walks past a door.
   Natural for a street, but the "same wall" continuity breaks for 2f.
2. f479 (last frame): poster is half out of frame at the right edge (rainbow wig visible, face mostly out).
   He is looking right at it, so it reads — but the poster is not fully in frame at the end.
3. Poster face angle: FRONT in K2/K3/B/C grids; PROFILE in K4/D grids (beat-boundary change).
   Eyes are on him in all of them — that is the beat.
4. Portrait cells are pillarboxed on black (fit-within-1080, panels-fill method, same as CUTs 102–110).
   Ozzie is smaller in the walk beat than in the landscape keys — the push-in is partly the cell size.
5. 15 grid-boundary reframing jumps at 20–34% — the method (each grid = a new framing), not a strobe.
6. VOX-OZZIE MISSING_CLIP — the line "oh, you lookin' at me now? …good. look." is NOT in the audio.
   No Ozzie voice reference exists; nothing invented.
7. Rustle SFX (f193–216) is a SYNTHESIZED stand-in (band-passed noise, crinkle envelope), not a real paper recording.
8. A5 durag-tail cells (r1c4, r2c3) excluded as spares — durag tail streams long/flowing, inconsistent
   with the short tied tail elsewhere.
9. BG plate is REFERENCE ONLY (its poster face is a feminine anime face, not the cut's wigged-Dion face) —
   it was NOT composited into any frame.
10. K1: the walk-start key request was refused (integrity_check_failed) and was NOT re-issued in any form.
    The f001 slot is covered by the A1 grid's best cell (a1-c01), per the CUT 105 K4 precedent.
11. Horde attempt 1 timed out (job 1a24b733, never executed) — not chased, not re-issued. Built-in generation used.
12. Keys K2/K3/K4 v1 (no-face poster) retained in keys/ per SHOW-HIM-EVERYTHING, never slotted.

## Method
Panels-fill. 4 keys (K2-r2/K3-r2/K4-r2 + A1-c01 as the K1 slot) + 23 grids (269 cells, 250 slotted, 19 spares).
No puppet, no 3D BG, no square crops, no zoompans. True motion only (owner standing law).
Frame map: framemap.py (validated: 250 unique, 480f, holds f215/f385 4f, 12.50/sec).
Crop: even division, 12px inset (gutter-blackness detection failed on 9 grids — Ozzie's black clothing
makes false gutter bands; A8 is 3x3=9, not 12).
