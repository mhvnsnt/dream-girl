# PROVENANCE — CUT 101 v2

- Character cels: **CONSTRUCTED_GENGA / CONSTRUCTED_DOUGA** from the owner's
  restored Quezada design sheet and approved cutout (clean anime ink already
  in the sheet). Not AI-generated faces. Not a threshold of a photograph.
  Likeness anchors checked against `docs/BIBLE.md` (dreads-over-eyes, septum,
  branch mark, full neck tattoo with throat eye, lettered hands, graphic tee,
  strapped pants, platform boots).
- Stand: extracted from the same design sheet (blue spectral guardian).
  Forming inbetweens are constructed (opacity, scale, energy strokes).
- Background: **NOT AI_PLATE**. Painted in-repo by
  `tools/cuts/pipeline_v2/paint_room_v2.py`. Deposited as
  `production/backgrounds/ep01/quezada-room-morning/*-v2.png`.
- SFX: same as v1 — Kenney CC0 cloth rustle; synthesized room tone and
  shimmer (SYNTHESIZED_STAND-IN). `VOX-QUEZADA` is MISSING_CLIP.
  See `sfx/PROVENANCE-SFX.md`.
- Tools: Blender 5.2.0 LTS EEVEE, Python/PIL/numpy, ffmpeg pipe to H.264.
- Rebuild: `python3 tools/cuts/build_cut.py cut101-v2`

- Delivery mp4 SHA256: `0b53b28d623b2f3f43efd406a84bca4614c3f229ed9fff850c50c81c5d7f904a` (1280x720 24fps h264 + aac, 20.00 s).
