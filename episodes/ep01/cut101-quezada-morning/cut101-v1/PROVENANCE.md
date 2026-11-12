# PROVENANCE — CUT 101 v1 (build alias cut002)

Dream Girl Episode 1, **CUT 101 — QUEZADA, MORNING**. There is no boarded
cut numbered CUT 002; this is the next episode-order cut after 001R,
rebuilt by `python3 tools/cuts/build_cut.py cut002`.

20.00 s, 480 frames, 24 fps, 1920×1080. Layout, angle (MS eye-level),
50 mm, timing, and the last-2 s CU ending follow
`episodes/ep01/storyboard-e-konte-v1.md` § CUT 101.

**Pipeline V2** (drawn genga + douga), see
`docs/production/PIPELINE-V2-DRAWN.md`. Not a cutout puppet.

## Honesty labels

- **CONSTRUCTED_GENGA / CONSTRUCTED_DOUGA** — each file under `drawings/`
  is a distinct cel with freshly stroked on-model line art, flats, cel
  shadow, and highlight, traced from the owner's approved
  `designs/cutout-quezada.png` and the blue Stand on the approved design
  sheet. Genga are constructed pose-change keys; douga are constructed
  inbetweens of that line art. They are not hand-penciled by a human key
  animator, and they are not one raster slid around. The timesheet
  separates genga vs douga; the contact sheets show the distinct drawings.
- **SINGLE_ANGLE** — the approved body is a front pointing pose. The
  "point extends" and head-tilt keys are on-model constructions from that
  sheet, not a newly drawn turnaround. The sheet's profile head study was
  not interpolated into this version.
- **MISSING_CLIP** — `VOX-QUEZADA` line *"…you're early."* is not in the
  mix.
- **SYNTHESIZED_STAND-IN** — room tone and Stand shimmer are synthesized
  (`sfx/PROVENANCE-SFX.md`). Cloth rustles are Kenney RPG Audio, CC0.
  A matching CC0 bedroom room-tone exists on Freesound but the WAV
  download requires an account this environment does not have.
- **NOT AI_PLATE** — BG plates are painted in-repo and live in the
  location library `production/backgrounds/ep01/quezada-room-morning/`
  (see `production/backgrounds/INDEX.md`; branch `bg/ep01-locations`
  owns that library). No generative image model. Quezada's face was not
  AI-generated.
- The pieces-v2 kit head was not used (earring law; this cut is Quezada).

## Tools

- Blender 5.2.0 LTS (commit fbe6228777e7, build date 2026-07-14)
- Rebuild: `python3 tools/cuts/build_cut.py cut002`
- Drawings: `tools/cuts/pipeline_v2/draw_cels.py`
