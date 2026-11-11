# Pipeline V1 — Cutout puppet (simple scenes)

Owner verdict, 2026-11-11 (CST): the cutout-puppet method is **fine** and is
the documented V1 pipeline for **simple scenes**. CUT 002 and forward use
[PIPELINE-V2-DRAWN.md](PIPELINE-V2-DRAWN.md).

## When to use V1

Use V1 when the board is simple held acting, a settle, a blink, a small
weight shift, or a first layout/blocking pass, **and** the timesheet can
stay honest about what a "drawing" is.

Do **not** use V1 for CUT 002 / CUT 101 or any later boarded cut. Those
are V2 (frame-by-frame genga + douga).

## What V1 is

A 2.5D Blender EEVEE cutout puppet built from the owner's approved
separated art (or an approved full-figure split into planes). Planes are
parented to empties, keyed on twos/threes, composited over multiplane BG
plates with a real camera move.

This is a **posed composite of the same approved pieces**, not newly inked
genga/douga. The line art is not a new drawing on every exposure.

## Honesty rules (binding)

These sit on top of `REAL-DRAWINGS-AND-LIKENESS-LAW.md`:

- Label the cut **CUTOUT_PUPPET**.
- Count **cutout-puppet exposures**, never claim unique inked genga/douga.
- Do not call a 3D transform, blink-swap, or scale pulse "a new drawing."
- Do not AI-generate a locked face. Do not use the pieces-v2 kit head
  (earring law). Derive lids, if any, from the approved head and label
  **DERIVED_LIDS**.
- Missing voice is **MISSING_CLIP**. Synthesized SFX is
  **SYNTHESIZED_STAND-IN**.
- Never overwrite an earlier version folder; add `.../cutNNN-v2/` etc.
- Pad every character texture to its alpha bbox + a transparent margin
  so canvas-edge mesh lines do not show up as seams (the CUT 001R v1
  chest/hip seam; fixed in CUT 001R v2).

## Build

From a repo root with `./setup_toolchain.sh` already run:

```bash
python3 tools/cuts/build_cut.py cut001r      # CUT 001R v1
python3 tools/cuts/build_cut.py cut001r-v2   # CUT 001R v2 (same animation; seam + lid fix)
```

Scripts:

- `tools/cuts/prepare_cut001r_assets.py` / `prepare_cut001r_v2.py`
- `tools/cuts/cut001r_blender.py` / `cut001r_v2_blender.py`
- Orchestrator: `tools/cuts/build_cut.py`

Outputs live under `episodes/ep01/cut001r-tammy-puppet/cut001r-v1/` (and
`cut001r-v2/`). PNG frame sequences are gitignored and rebuilt; the mp4,
timesheet, check frames, SHA256SUMS, and PROVENANCE.md are committed.

## Reference cut

CUT 001R — Tammy, colour-reveal performance (4 s, 96 f, 24 fps, on twos).
E-konte: `episodes/ep01/storyboard-e-konte-v1.md` §2. Honest count: 46
body/face exposures + 2 hair-layer offsets = 48 cutout-puppet exposures,
not 48 newly inked genga.
