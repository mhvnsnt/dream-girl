# TAMMY INTRO BEATS — FRAME MAP
Owner order 2026-11-12 ~19:26 CT: Tammy in the intro, just a little bit.
2D douga only (no 3D rig). Grid method, tweening only — no interpolation/RIFE.
1280x1280, 24fps, on twos (each drawing held 2f). Silent beats, no dialogue.

## BEAT A — "Rare Glimpse" — 3.0s (72f, 36 drawings, 12.0 dps)
Desk from behind. Pen draws on the tablet, a sketch forms.
Clip: proof/tammy-intro-beata-v1.mp4 (3,269,612 B)
sha256: 81a5162e37795afc048b7e75fc294cf011e5d3d2c45e2092d3658a9903817974

| Cells | Frames | Grid source | Action |
|---|---|---|---|
| 01–12 | 1–24 | beata-g1 (media-generation-beata-g1-0-a7833996-56f4-40a5-98be-af2314df8985.webp) | Back of head, pen over BLANK tablet; pink room, plushies, night window |
| 13–24 | 25–48 | beata-g3 (media-generation-beata-g3-0-3eef3900-cb29-4d53-9494-880417c7da95.webp) | Sketch forms on the tablet; head turns slightly; pen draws |
| 25–36 | 49–72 | beata-g4 (media-generation-beata-g4-0-26b87f25-ee60-4e20-a044-8f386ac14112.webp) | Wider desk shot; tablet shows a FINISHED chibi drawing |

## BEAT B — "The Turn" — 4.0s (96f, 48 drawings, 12.0 dps)
Turn over the shoulder → facing camera. Hair settles, blink, smile softens.
Clip: proof/tammy-intro-beatb-v1.mp4 (3,822,651 B)
sha256: cd15c65b33bab019fdf796603d3eb5bbc11fa9e95b7c0762729e49594750362b

| Cells | Frames | Grid source | Action |
|---|---|---|---|
| 01–12 | 1–24 | beatb-g1 (media-generation-beatb-g1-0-c6932b46-775e-496a-92cc-22c5946c12c7.webp) | Profile from behind; cross tattoo + spiked choker; turn begins |
| 13–24 | 25–48 | beatb-g2r (media-generation-beatb-g2r-0-0abbec0b-14e4-40f5-9017-0553eddd28d5.webp) | Turn completes to FRONT FACE; eyes open, hair wild then settling |
| 25–36 | 49–72 | beatb-g3 (media-generation-beatb-g3-0-59eabf83-6d9c-4bdd-ac8b-2433bea5347e.webp) | Front face, soft closed-lip smile builds slowly |
| 37–48 | 73–96 | beatb-g4 (media-generation-beatb-g4-0-d1730455-1ccf-4051-8b81-3d2cef9c0411.webp) | Smile softens further; eyes look slightly aside; hold |

## BEAT C — "The Smile" — 4.0s (96f, 48 drawings, 12.0 dps)
Close-up. Laugh peaks → eases → soft smile → hold. Selective color (pink/confetti bg).
Clip: proof/tammy-intro-beatc-v1.mp4 (3,891,723 B)
sha256: b47657ea625a7ea5ed9fda040c25dfd0c775d0f725143526973abb9cd6829f0a

| Cells | Frames | Grid source | Action |
|---|---|---|---|
| 01–12 | 1–24 | beatc-g1 (media-generation-beatc-g1-0-5830e992-7098-4d29-a9e2-288879d9f34b.webp) | Close-up, soft closed-lip smile; pendant at frame bottom |
| 13–24 | 25–48 | beatc-g2 (media-generation-beatc-g2-0-e5514978-6bad-4cd5-9adf-f5600b316d43.webp) | LAUGH PEAK — eyes closed, mouth wide open, teeth + tongue |
| 25–36 | 49–72 | beatc-g3 (media-generation-beatc-g3-0-cd67dfd2-d773-4bd7-8a93-fd43c888f2ca.webp) | Laugh eases — eyes open, big smile, confetti background |
| 37–48 | 73–96 | beatc-g4 (media-generation-beatc-g4-0-372037e5-fdba-48a6-9cb9-79222649781d.webp) | Soft smile; pendant GLINTS (star sparkle); hold to end |

## TOTALS
- 3 beats, 11.0s total (264f @24fps), 132 unique drawings, 12.0 dps overall.
- All cells 1280x1280, square-cropped from 1344x1792 grids at vfrac 0.50 (head + tablet both in frame).
- Crop tool: crop_cells.py (panel bbox from non-pink mask + even division + gutter refine; asserts 12 cells/grid).
- UNUSED grids (kept on file, never in a clip): A-g2 (mixed camera + hair color switch), B-g2 (turn restarts), A-g2r (generator zoomed into the tablet mid-grid; tablet-face sequence kept for a future insert).

## REFERENCES
- V4 sheet: designs/media-generation-tammy-character-sheet-v4-0-c9cc25d6-663c-4921-a8e5-e4211ec358e6.webp
- Identity anchor: real portrait 1000183136_7_8ms5.png (+ the other 8 owner portraits).
- Intro language: B&W manga + pastel pink anchors, selective color, diary language.
