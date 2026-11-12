# PROVENANCE — CUT 001R v2

Dream Girl Episode 1, CUT 001R v2 — same 4.00 s / 96 f / 24 fps performance
as v1, in a new folder (`cut001r-v2/`). v1 is untouched. Pipeline **V1
(cutout puppet)** — see `docs/production/PIPELINE-V1-PUPPET.md`.

## What changed vs v1

- **Seams:** v1 used full 940×2282 rectangular meshes; art touching the
  canvas edge read as white/pink vertical lines at the chest and hip.
  v2 composites torso+legs+boots+arms into one BODY plane and crops every
  character texture to its alpha bbox + 32 px transparent pad. Before/after
  stills of the same frames are in `before-after/`. Looked at: f0001 chest,
  f0001 hip (seams gone), f0080 face.
- **Lids:** derived closed lids use cheek-sampled skin and a tighter
  right-eye aperture cover. **The full 96-frame v2 render did not switch
  the head to the closed lid at f80** (eyes stay open in
  `check-frames/blink-closed-f80.png` and in the mp4). A pre-full-render
  test of f80 had the lid fix; the scale-to-zero / layered-action blink
  keys did not evaluate in the full run. Labeled **DERIVED_LIDS** and
  **BLINK_NOT_IN_FULL_RENDER**. Further 001R polish was deprioritized
  after the owner asked for Pipeline V2 on CUT 002.

## Honesty labels

Same as v1: **CUTOUT_PUPPET**, **SINGLE_ANGLE**, **TABLET_POSE**,
**MISSING_CLIP**, **SYNTHESIZED_STAND-IN**, **DERIVED_LIDS**, **NOT AI_PLATE**,
plus **BLINK_NOT_IN_FULL_RENDER**.

## Tools

- Blender 5.2.0 LTS (commit fbe6228777e7, build date 2026-07-14)
- Rebuild: `python3 tools/cuts/build_cut.py cut001r-v2`
