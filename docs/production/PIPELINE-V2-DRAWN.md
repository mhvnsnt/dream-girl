# Pipeline V2 — Drawn genga / douga (CUT 002 and forward)

Owner verdict, 2026-11-11 (CST): CUT 002 and every cut after it must be
**real studio-style frame-by-frame animation** — multiple distinct
drawings per cut, not one image deformed. This is that pipeline.

V1 (cutout puppet) stays available for simple scenes; see
[PIPELINE-V1-PUPPET.md](PIPELINE-V1-PUPPET.md).

## What V2 is

A cut is a stack of **separately drawn cels**:

1. **Genga (keys)** — a new drawing for each pose change the e-konte
   calls for (a new key pose, a new head angle, a redrawn limb, a new
   eye or mouth state, a Stand form key).
2. **Douga (inbetweens)** — on twos for normal acting, on ones for fast
   action, on threes only when the board says so (e.g. CUT 101 Stand).
   Each inbetween is its own line-art drawing, not a fade or a transform
   of one raster.
3. **Clean line art** — every drawing is freshly stroked from on-model
   line construction (traced from the owner's restored model sheets /
   turnarounds / approved cutouts).
4. **Shiage** — flats + cel shadow + highlight, locked to the model
   colors, not a generative reinterpretation.
5. **Composite** — cels over an anime-standard BG (perspective, lighting,
   depth layers), with a real camera move / multiplane, plus SFX.
   Background plates live in `production/backgrounds/` (see that folder's
   INDEX.md and branch `bg/ep01-locations`). Do not start a competing BG tree.

The tool path is Blender Grease Pencil when the GP frame import holds,
with Krita or Tahoma2D as a frame source if those DCC are installed.
Raster cels (line + color + shadow + highlight) are always written so
the cut still rebuilds if a GP API changes.

## Likeness

- Trace and construct from the owner's approved sheets, turnarounds, and
  cutouts already in the repo.
- Never AI-generate Tammy's face (or any likeness-locked face).
- Stay on model: anchors in `docs/CAST.md` / the character's design sheet
  are not optional. A modest head tilt from a front sheet is labeled if
  no in-between angle was boarded as a new turnaround.

## Counting

The timesheet records **genga vs douga** separately. A drawing counts
only when the line art itself is a different drawing
(`REAL-DRAWINGS-AND-LIKENESS-LAW.md`). Playback frame rate is not a
drawing count. Contact sheets show the **distinct drawings**, not every
held playback frame.

Honesty labels still apply: **MISSING_CLIP**, **SYNTHESIZED_STAND-IN**,
and any construction limit (for example a single approved body angle)
must be named in PROVENANCE.md. Do not pad the count to a table number
in the e-konte.

## Build

CUT 002 is not a boarded number. `PRODUCTION-PLAN.md` says CUT 002+ is
set by the manga storyboard; the next episode-order cut after 001R is
**CUT 101 — QUEZADA, MORNING**. The rebuild alias is `cut002`.

```bash
python3 tools/cuts/build_cut.py cut002
python3 tools/cuts/build_cut.py cut002 --skip-render   # drawings, plates, scene
python3 tools/cuts/build_cut.py cut002 --from-frame 1 --to-frame 48
```

Scripts:

- `tools/cuts/pipeline_v2/draw_cels.py` — trace the model, build genga,
  inbetween douga, write distinct cels + stroke JSON + a drawings contact
  sheet
- `tools/cuts/prepare_cut002.py` — drawings + anime BG plates + SFX +
  X-sheet (genga/douga columns)
- `tools/cuts/cut002_blender.py` — multiplane BG, cel / Grease Pencil
  frame sequence, camera (MS eye-level, slow push-in, CU ending)
- Orchestrator: `tools/cuts/build_cut.py cut002`

Outputs: `episodes/ep01/cut101-quezada-morning/cut101-v1/`. Composite
PNG frames are gitignored and rebuilt; drawings, mp4, timesheet, check
frames, contact sheet, SHA256SUMS, and PROVENANCE.md are committed.

## What this is not

- Not a cutout puppet (no single textured mesh leaned around for
  "drawings").
- Not Ken Burns, not a crop-slide, not a scale pulse counted as douga.
- Not a claim that a script replaced a human key animator. Genga are
  constructed on-model from the approved art; douga are constructed
  inbetweens of that line art. Both are distinct drawings. The
  timesheet and PROVENANCE say so.
