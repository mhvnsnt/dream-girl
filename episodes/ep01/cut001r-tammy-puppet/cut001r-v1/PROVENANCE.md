# PROVENANCE — CUT 001R v1

## What this cut is

Dream Girl Episode 1, CUT 001R — "Tammy, colour-reveal performance."
4.00 s, 96 frames, 24 fps, 1920×1080, character animation on twos.

This is a **2.5D Blender cutout-puppet cut** built from the owner's approved
Tammy art already in the repo. It is **not** 48 newly inked genga/douga
drawings. The timesheet still numbers 46 body/face exposures + 2 hair-layer
offsets = 48, matching the e-konte plan's count, but each exposure is a
posed composite of the same approved pieces.

## Honesty labels

- **CUTOUT_PUPPET** — motion is a cutout rig of one approved figure, not
  newly drawn line art per exposure.
- **SINGLE_ANGLE** — the source figure is a front/3-quarter standing pose
  (`designs/tammy-figure-fullbody-v1.png`). The board asked for a head turn
  from 3/4-away to 3/4-toward camera. That turn is a modest 2.5D yaw of the
  head/hair planes, not a newly drawn turnaround. Labeled as such.
- **TABLET_POSE** — the approved figure holds the tablet up; the board
  asked for it "low at her side." The approved art was not redrawn.
- **MISSING_CLIP** — `VOX-TAMMY` line *"oh. you're here."* is not in this
  mix. All 8 voice reference clips are still missing. The cut is silent of
  dialogue.
- **SYNTHESIZED_STAND-IN** — room tone, petal tick, and sparkle are
  synthesized in `tools/cuts/prepare_cut001r_assets.py`. They are not CC0
  field recordings.
- **DERIVED_LIDS** — blink half/closed heads are painted lids over the
  approved `tammy-head.png` eyeballs, using cheek-sampled skin. They are
  not newly inked eye drawings. The right eye's lower-inner sclera is
  not perfectly covered.
- **NOT AI_PLATE** — background plates were painted in-repo (Python/PIL)
  using the restored EP1 cover sunburst (`designs/layers-ep1-cover/00-background.png`)
  plus cel-flat window/shelf/garland. No generative image model was used
  on this cut. Tammy's face was never AI-generated or replaced; blink lids
  are painted from skin sampled on `tammy-head.png`.
- The pieces-v2 kit head (hoop earrings, different face) was **not** used
  (earring law + likeness lock).

The superseded draft
`episodes/ep01/cut001-tammy-weight-shift/dreamgirl_ep01_cut001_tammy-weight-shift_draft_v1.mp4`
was not built on (see that folder's NOTES.md).

## Tools

- Blender 5.2.0 LTS
- ffmpeg (see `./setup_toolchain.sh` / `.toolchain/paths.env`)
- Python 3 + Pillow + reportlab
- Rebuild: `python3 tools/cuts/build_cut.py cut001r`

## Source files (character)

- `designs/tammy-figure-fullbody-v1.png` — approved full-body figure of record for this cut
- `episodes/ep01/cut001r-tammy-puppet/pieces/tammy-*.png` — separated aligned pieces
- Derived blinks: `cut001r-v1/derived/head_eyes_{open,half,closed}.png` (open is a byte copy of `tammy-head.png`)

## Source files (background)

- `designs/layers-ep1-cover/00-background.png` (restored pink sunburst, PR #5)
- In-repo painted window, shelf, plush silhouettes (no faces), ribbon garland

## Layout (from `episodes/ep01/storyboard-e-konte-v1.md` §2.1)

- Setting: Tammy's room, diary space, full colour, 16:9
- Camera: mid-shot, eye-level, 50 mm; slow truck-in 4% + drift 2% left over 96 f
- Multiplane: BG-1 far wall, BG-2 near shelf/garland
- Rate: 24 fps playback, character on twos, FX on threes
