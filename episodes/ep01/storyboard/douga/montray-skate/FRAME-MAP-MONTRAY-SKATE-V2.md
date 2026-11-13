# FRAME MAP — Montray Skateboarding v2 (48fps)
Clip: proof/montray-skate-v2.mp4 — 576f / 12.00s / 48fps / 1280×1280.
Assembly: assemble_v2.py --level 13 (streamed). Gate report:
GATE-REPORT-montray-skate-v2.md. Safety JSON: proof/montray-skate-v2-safety.json.

## BEATS (frames @ 48fps; each beat 144f = 3.00s)
- BEAT A [f0–143] — MANGA V1. WIDE, low angle, static. Push-off at the bowl edge.
  B&W manga ink panels, speed lines, pink background. 120 drawings, 40.00 dps.
  Keys 36 (beata-g1/2/3) + inbetweens 84 (7 grids × 12). Holds: every 5th
  drawing 2f (24 holds). Dark shoe-cutaway cell beata-g2-02 at v2 f52–53.
- BEAT B [f144–287] — RAMP TO ANIME. FOLLOW CAM, low angle tracking. Push,
  crouch, ollie setup. Color bleeds in (B&W → pastel pink → full canon color).
  116 drawings, 38.67 dps. Keys 36 (beatb-g1/2/3) + inbetweens 80 (7 grids × 12
  minus 4 dropped). Holds: every 4th of first 112 drawings 2f (28 holds).
  DROPPED: beatb-v2g4-10/11/12 (ran past end key into takeoff),
  beatb-v2g3-09 (stray floating wave+star graphic on the bowl wall).
- BEAT C [f288–431] — ACTION PEAK. ORBIT CAMERA around the trick + FISHEYE on
  the landing. Ollie over the coping, airborne, board grab (indy/melon),
  carve/pump, touchdown with wheel sparks. 143 drawings, 47.67 dps (on ones).
  Keys 71 (beatc-g1..g6 minus beatc-g5-10, excluded: camera-roll inversion pop)
  + inbetweens 72 (6 grids × 12). Holds: last drawing (beatc-g6-12) 2f only.
- BEAT D [f432–575] — BACK TO FLIPBOOK → ANIME. Landing, roll away, big grin
  to camera. Manga panels dissolve back into full anime color. Ends on the
  grin + very wide close. 132 drawings, 44.00 dps. Keys 36 (beatd-g1/2/3;
  beatd-g3-09 is the parent redraw — single board, hands on hips) +
  inbetweens 96 (8 grids × 12). Holds: hero grin beatd-g3-08 held 4f + 9 even
  2f holds.

## TOTALS
- Drawings: 511 (keys 179 + inbetweens 336 − 4 dropped). 42.58 dps overall.
- Frames: 576 (511 drawing-frames + 65 hold frames). Max hold 4f.
- Trick list: push-off → wall ride → ollie setup → ollie over the coping →
  airborne apex (orbit) → board grab → carve/pump → fisheye landing →
  touchdown w/ wheel sparks → roll out → nose-pop → foot-brake stop → step
  off → final grin → wide close.

## POST
- Satsuei grade (linear light): lin*1.015 + 0.004 lift, warm tint R×1.015 /
  B×0.985, saturation ×1.05 about luma.
- Deflicker leveling (--level 13): per-frame gain setting each frame's mean
  relative luminance to the 13-frame centered moving average. Gains 0.518–
  1.889, mean 1.018.
- Safety: WCAG PASS + Japan PASS (max 2 general flashes/s, red 0/s).
