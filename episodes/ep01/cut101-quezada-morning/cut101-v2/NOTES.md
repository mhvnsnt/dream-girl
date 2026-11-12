# CUT 101 v2 notes (keep v1)

Pipeline V2 — 152 unique drawings
(7 Quezada genga + 97 Quezada douga +
4 Stand genga + 44 Stand douga).

v1 read as a posterized photo trace, with near-identical drawings (arm only),
a flat box BG, and a magenta missing-texture Stand. This version:

- Uses the owner's restored design-sheet ink (`designs/cutout-quezada.png` +
  the Quezada sheet) as clean line art. No threshold/posterize pass.
- Distinct keys: point start / mid / extend, weight shift, head turn, breath,
  notice head-tilt. Inbetweens on twos (Stand on threes) with eased arcs.
- Cel shadow (cool, window-far) and a warm window rim.
- BG plates upgraded in `production/backgrounds/ep01/quezada-room-morning/`
  as `*-v2.png` (library can adopt; v1 plates left in place).
- Stand is the sheet's blue guardian, sequence `drawings/stand/hold/f0001.png`
  for all 480 frames (transparent until f289) so the texture path cannot go magenta.

See check-frames/ and contact-sheet-keys.png before judging.

## Check frames looked at (this pass)

`check-frames/start-f001.png`, `point-end-f144.png`, `hold-end-f288.png`,
`stand-mid-f360.png`, `stand-full-f432.png`, `end-cu-f480.png`.
Also `contact-sheet-keys.png` (the 7 Quezada genga).

- Line art is the owner's sheet ink, not the v1 posterized trace.
- Point extend is visible between f001 and f144; notice head-tilt is visible
  on N-24 and in the CU.
- Stand texture is present (no magenta). At f360 it is mid-form; at f432–f480
  the flipped Stand sits behind the reflection and the two pointing hands
  overlap in the CU, which is the boarded ending beat.
- An earlier v2 check had black Grease Pencil polygons over the CU; those
  were removed before the delivery render. Room is still on the dark side
  in the push-in (the morning window falls off-frame); BG is a painted
  graphic upgrade of the v1 boxes, not a finished art-director plate.
- A small fingertip crumb can still appear near the point in the notice
  keys. `VOX-QUEZADA` is MISSING_CLIP.
