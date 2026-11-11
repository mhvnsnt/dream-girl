# CUT 101 v1 notes (build alias cut002)

Pipeline V2 — 152 unique drawings (8 Quezada genga + 96 Quezada douga +
4 Stand genga + 44 Stand douga). Timesheet and
`contact-sheet-drawings.png` / `contact-sheet-stand.png` list them.
These are constructed on-model cels, not hand-penciled genga.

## Check frames looked at (this pass)

`check-frames/start-f001.png`, `point-end-f144.png`, `hold-end-f288.png`,
`stand-mid-f360.png`, `stand-full-f432.png`, `end-cu-f480.png`.

Camera push-in from MS toward the mirror, then a CU at f480, is visible
between f001 / f144 / f480. A darkened X-flipped reflection of the
Quezada cels sits in the painted mirror.

## Not in this pass

- The full 20.00 s / 480-frame mp4 was not rendered. The box had ~300–500 MB
  free (a 480-frame PNG sequence is ~1.4 GB). Rebuild:
  `python3 tools/cuts/build_cut.py cut002` on a machine with more disk.
  `build_cut.py` renders in 24-frame chunks.
- The Stand *drawings* exist (`drawings/stand/S-01.png`–`S-48.png`) but
  the Stand image-sequence plane did not display in the check frames
  (hot magenta missing-texture at f360 / f432 / f480, plus a GPU texture
  error in the Blender log). Grease Pencil energy strokes did evaluate
  (black strokes in the CU).
- Line clean on Quezada is a first pass: shirt/pants texture was partly
  traced as ink, so cels are noisier than the approved cutout. On-model,
  not show-final shiage.
- BG is a first-pass painted location plate (perspective, morning window,
  posters, chains, mirror, FG bed) in
  `production/backgrounds/ep01/quezada-room-morning/`. Graphic, not a
  finished art-director background. An exposure bug (`ImageChops.add`
  scale=12 crushing the plate to black) was fixed before these check
  frames.
- `VOX-QUEZADA` is MISSING_CLIP. Room tone and shimmer are synthesized;
  cloth rustle is Kenney CC0. See `sfx/PROVENANCE-SFX.md`.
