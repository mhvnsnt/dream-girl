# Janae 3D — Checkpoint

Build started 2026-11-11 (owner order 11:15 CT: MPFB + Google GNM + Grease
Pencil, 3D characters that look 2D anime, wired into this repo).

## Spec of record
- Body: `designs/janae-basebody-full-sheet-v1.jpg` (OWNER-APPROVED 2026-11-11)
  + `designs/media-generation-janae-body-outfit-sheet-v1-0-200082e7-6068-4da9-9e42-1f848b1ede73.webp`
  (locked likeness/figure reference). Very large bust, FULL SOFT UNCINCHED
  midsection, very wide hips, very thick thighs, full upper arms, deep warm
  brown skin.
- Face: aw0qP v6 softjaw = FACE OF RECORD (owner-approved 2026-11-10) —
  narrower heart shape, cheekbones widest, SHORT soft jaw, small rounded
  chin, full cheeks. (Features — winged liner, lashes, piercings, dermals —
  are the later detail pass, not v0 geometry.)
- Height: NOT public → never stated. Builds use relative proportions +
  a labelled staging scale (1.66 m in `janae_params.json`).

## State
- Toolchain: PROVEN end-to-end (see TOOLCHAIN.md). Blender 5.2.4 + MPFB
  2.0.18 + GNM v3 weights (hash gate PASS) + GP Line Art.
- GNM face fit v0: DONE, gates passed — round 3 fit (`gnm_fit.py` SPEC:
  jaw taper 0.66 at chin, sub-nasal compress 0.70, cheekbone push 1.07,
  temple 0.93; ridge_lambda 0.004, clamp 4.0): jaw/cheekbone 1.057 →
  **0.850** (gate ≤0.88); lower-face share 0.306 → **0.2849** (gate ≤0.285);
  skin residual mean 4.60 mm. Params: `janae_gnm_params.json`; portable
  mesh: `janae_gnm_head.obj`.
- Body: MPFB macro + detail targets (`janae_params.json`, v0-r8) + a
  recorded post-bake width warp (`body_width_warp` control points — MPFB
  targets saturate ~10% short of her sheet widths; the warp closes the
  measured gap, neck zone untouched). Arms posed DOWN to her sheet stance
  (MPFB "default" rig, posed + applied as rest pose; v0 is a static base).
- Join: MPFB head cut at the neck ring; GNM neck bib tucked ×0.82 inside
  the body; body ring tapered inward 10% over its top 30 mm. A faint seam
  line at the throat can remain in v0 — welded join is a rig-pass item.
- Look: toon ramp (Diffuse → ShaderToRGB → constant ColorRamp, split 0.30)
  → Emission; GP Line Art over collection "JanaeRig", **radius 0.004 m**
  (GPv3 radius is in metres — 1.6 was the black-blob bug); colours are
  authored sRGB in the params and converted to linear in the script
  (feeding them raw washes the skin pale). View transform: Standard.
- `janae_v0.blend` is saved with the staging scale BAKED (total 1.66 m).

## Measurements (render silhouette vs sheet)
Two methods, both in `measure_render.py`:
- Fixed bands (step-0 method; the numbers in `janae_params.json`):
  sheet hips .314 / waist .283 / belly .288 / bust .302–.314 / head .133 /
  waist÷hips .90.
- Anchored profile (fairer: hips = widest run in the hip zone, waist =
  narrowest run in the mid-torso zone, belly = widest between them):
  sheet — head .177 / bust .370 / waist .255 / belly .359 / hips .359 /
  waist÷hips .712.
- v0 render (anchored, final build-13 generation): head .166 / bust .329 /
  waist .267 / waist÷hips .579 (belly and hips read .46 by this method
  because her hands hang against her thighs and the outline bridges the
  gap — arm-span contamination, present in the sheet's own fixed-band
  numbers too; torso-only widths track the sheet within ~5% on waist).
  Sheet anchored: head .177 / bust .370 / waist .255 / belly .359 /
  hips .359 / waist÷hips .712.
- Comparison board (`comparison_board.png`): sheet left, v0 front + 3/4
  right. Own-eyes verdict: body-type family HOLDS (full soft uncinched
  midsection, wide hips, thick thighs, deep warm brown skin matches,
  arms down, long black hair). Remaining gaps, stated plainly: the v0
  figure is still ~10% slimmer than the sheet on bust span (−11%) and
  thigh/calf fullness (her sheet thighs stay massive to the knee; v0
  tapers); the face is GNM-neutral (no features yet); the hair backing
  shell pokes out as a dark panel behind the head in front/3/4 (one-line
  fix already in `build_janae.py`, build 14 — see the blocker below).
  The back view's strand-split curtain reads as hair, not a slab.

## LANDED (2026-11-11 ~20:14 CT)
- Branch `janae-3d-v0` (commit c989a58) merged to main:
  **6fb3241a1f395a6dcc56dad3dcf94b98c8dc3467**.
- Read back from main (Contents API + recursive tree): EVERY payload
  size matches local exactly — janae_v0.blend 2,123,691; janae_gnm_head.obj
  4,024,862; comparison_board.png 1,192,320; renders front 696,263 /
  threeq 691,718 / side 673,010 / back 663,869; build_janae.py 23,959;
  gnm_fit.py 9,227; janae_gnm_params.json 9,482; janae_params.json 3,596;
  measure_render.py 3,412; make_board.py 2,970; CHECKPOINT.md 5,763;
  TOOLCHAIN.md 2,834; setup_toolchain.sh 1,881;
  docs/production/3D-CHARACTER-PIPELINE.md 3,590.
- Generation note: landed blend + renders are build-13 generation;
  landed build_janae.py is build-14 (backing-shell fix included).
  Re-run the build command in the VM-blocker section once mmap works
  again to regenerate the matching blend + renders.

## VM BLOCKER (2026-11-11 ~19:53 CT, still active at 20:12 CT)
The VM's sandbox started denying `mmap` system-wide (Python `mmap`
→ PermissionError; Blender prints `mmap() failed: Operation not
permitted`, then cannot save .blend files or render). Regular file
writes flap (sometimes denied, sometimes fine — retry works). Because
of this, build 14 (the one-line backing-shell offset flip, already
edited into `build_janae.py`) could NOT be built or rendered. Re-run
once the block clears:
`xvfb-run -a env -u PYTHONPATH ~/workspace/_models-ship-20261109/intake/blender52/blender -b --python build_janae.py -- --params janae_params.json --outdir renders --blend janae_v0.blend`
The landed `janae_v0.blend` + renders are build-13 generation; the
landed `build_janae.py` is already build-14 (fixed) — re-running it
regenerates the matching blend + renders.

## Known v0 gaps (honest list)
- Face FEATURES are GNM-neutral (plain eyes, straight mouth): her winged
  liner, lashes, glossy lips and brows are texture/detail-pass work.
- Faint seam line at the throat (see Join above).
- Hair is a v0 shell (scalp cap + back curtain + front strands); the front
  hairline reads straight across the forehead — strand/card hair is queued.
- Hands are MPFB stock (no stiletto nails yet).

## Queued after v0 (do NOT fake into v0)
- Tattoo sleeve (one arm) — texture pass.
- Nose piercings (septum + studs) + cheek dermals — detail pass.
- Stiletto nails — hand detail pass.
- Strand/card hair replacing the v0 shell; expression set (GNM expression
  params) + pose set once the show's rig pass starts.
