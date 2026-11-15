# CUT 111 — P-032, Ozzie, The Poster Moves

20s | 480f | 24fps | 1920x1080. 250 unique drawings = 12.50/sec (floor 12.00).
GATE PASS, self-grade V3. Owner approval NOT YET.

Ozzie walks past the same wall as CUT 105, now evening streetlight. The #BEAUWAY poster
(rainbow wig, cowboy hat, printed face) seems to have MOVED — its eyes are looking at him.
He notices (f193–288), double-takes on ones (f289–312), then grins — he likes it (f313–480).
The wigged form does NOT appear; the poster is an object only.

## Files
- `dreamgirl_ep01_cut111_v1.mp4` — SFX version (rustle f193–216, synthesized stand-in).
- `dreamgirl_ep01_cut111_v1_silent.mp4` — silent version.
- `GATE-REPORT.md` — verdict, measured numbers, own-eyes notes, disclosed defects.
- `DIFF-REPORT.md` — boundary / luminance / flash numbers.
- `FRAME-MAP.md` + `timesheet.csv` + `framemap.py` — the frame map (source of truth).
- `PREPRO.md` — pre-production decisions (count 252→250, poster face lock, eye shift, push-in method).
- `CHECKPOINT.md` — lane checkpoint.
- `cells/` — 269 cropped cells (250 slotted, 19 spares). `grids/` — 23 source grids.
  `keys/` — K2-r2/K3-r2/K4-r2 (slotted) + K2/K3/K4 v1 (no-face poster, unused, retained).
- `gate/` — own-eyes sheets (walk progression, beat boundaries, all-250 contact) + extracted frames.
- `assembly/` — build scripts + rustle wav + SHA256SUMS. (`frames_unique/` + `frames/` NOT staged:
  rendered 1080p frames are reproducible from cells/ via assemble.py.)
- `SHA256SUMS` — deliverable hashes.

## Audio
- VOX-OZZIE MISSING_CLIP — the line "oh, you lookin' at me now? …good. look." is NOT in the audio.
  No Ozzie voice reference exists; nothing invented.
- Rustle SFX f193–216: synthesized stand-in (band-passed noise, crinkle envelope).

## Disclosed (see GATE-REPORT.md for the full list)
f067 doorway cell (2f); f479 poster half-out-of-frame; K4/D poster face in PROFILE vs FRONT
in K2/K3/B/C; portrait cells pillarboxed on black (fit-in-1080); 15 grid-boundary reframes
20–34% (method, not strobe); K1 key refused, f001 covered by A1-c01.
