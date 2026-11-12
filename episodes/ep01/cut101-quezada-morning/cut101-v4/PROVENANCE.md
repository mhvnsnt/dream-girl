# PROVENANCE — CUT 101 v4 (genga key set)

Dream Girl Episode 1, **CUT 101 — QUEZADA, MORNING**. Board:
`episodes/ep01/storyboard-e-konte-v1.md` § CUT 101 (P-016 / P-017).
20.00 s, 480 frames, 24 fps, 1920×1080 (keys drawn 2048×1152, downscaled at build).

## Honesty labels

- **GENERATED_GENGA** — each of the 8 files under `drawings/` is a separately
  generated 2D anime key drawing, built-in generation conditioned on the
  official sheet (`designs/cutout-quezada.png`, `stand_blue.png`) as
  likeness-only reference — the Act 3 route (7/7). Each key is a new drawing
  with its own pose, eye state, and line art. No key is a transform, crop,
  slide, zoom, or recolour of another key. See `DIFF-REPORT.md` for the
  measured pair differences and the named change per pair.
- **OFFICIAL_SHEET_IDENTITY** — face, dreads, septum, branch mark, neck
  tattoo + throat eye-symbol, eye-graphic tee, strapped pants, platform
  boots, lettered hands, and the resolved blue Stand are drawn from the
  owner's approved sheets. No AI-generated face substitution: the sheet IS
  the identity source.
- **NOT_A_FINISHED_CUT** — 8 genga keys only. No mp4, no douga set yet.
  Assembling playback from 8 keys would be a slideshow and is not done.
- **NO_AI_INBETWEENERS** — ToonCrafter / AnimeInbet / EISAI / RIFE-anime and
  pose-guided diffusion on the locked face were NOT used (they conflict with
  `docs/production/REAL-DRAWINGS-AND-LIKENESS-LAW.md`). In-betweens, when
  made, are separate generated drawings, same method, same eye-gate.
- **NO_PIL_COMPOSITE_FRAMES** — no cut frame is a PIL/flat composite or paste
  assembly. `contact-sheet-keys.jpg` is a documentation montage of the 8
  finished drawings only, not a cut frame.
- **3D_TOON_NOT_USED** — v3's poseable 3D proxy (and DreamBot's v4
  `q_char_v4b.blend` lookdev, which fails its own gate per
  `work/char/WIP-STATUS.md`) were not rendered for these drawings. The v3
  check frames were pose/layout reference only.
- **NOT AI_PLATE** — room plates are the library v2 paintings inherited on
  this branch (`work/plates/` links). No generative background plates.
- **MISSING_CLIP** — `VOX-QUEZADA` ("…you're early.") is still missing.
- **SYNTHESIZED_STAND-IN (sfx)** — inherited from v3 staging on this branch
  (Kenney CC0 cloth; synthesized room tone / shimmer). See
  `work/sfx/PROVENANCE-SFX.md`.

## Method

1. Read the official sheets + v3 arm-arc frames with own eyes.
2. Generate each key as its own call: sheet as likeness-only ref, previous
   key and/or v3 frame as pose/layout ref, full pose described in text.
3. Eye-gate every key at zoom vs the sheet before landing (K2 v1 failed and
   was regenerated; see NOTES.md). No key lands ungated.
4. Measure consecutive-key differences (`DIFF-REPORT.md`), write timesheet
   with the REAL drawing count (8), land on branch `cuts/cut101-v4`.

## Files

- `drawings/K1-f001-wake.png` … `drawings/K8-f480-end-cu.png` (8 keys)
- `contact-sheet-keys.jpg` (documentation montage, 2×4)
- `NOTES.md`, `PROVENANCE.md`, `README.md`, `DIFF-REPORT.md`,
  `SHA256SUMS`, `timesheet.md`, `timesheet.csv`
