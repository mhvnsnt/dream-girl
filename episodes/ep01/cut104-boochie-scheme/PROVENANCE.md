# CUT 104 — PROVENANCE

## Sources (read-only repo: ~/workspace/dream-girl/)
- Konte: `storyboard-e-konte-v1.md` § CUT 104 (manga p.07 panel 3 → p.08 panel 1).
- Law: `docs/BIBLE.md`, `docs/CAST.md` (Boochie spec), `docs/production/
  MUSE-OPERATING-RULES.md`, `docs/production/TIMING-STANDARD.md`,
  `docs/production/templates/CUT-SPEC-TEMPLATE.md`,
  `skills/dream-girl-scene-builder/SKILL.md`, `AGENTS.md`.
- Likeness refs (identity only, never traced/pasted):
  - `designs/media-generation-boochie-character-sheet-v1-0-64d2a305-9985-4727-8fea-4cccb074c89e.webp` (v1 sheet)
  - `designs/work/boochie-face-ref.webp` (face close-up v1, DEFAULT likeness)
  - `designs/media-generation-boochie-body-outfit-sheet-v1-0-3da3ab61-d885-422e-a7e2-50b79218619a.webp` (body+outfit v1, owner-approved)
  - `cast-refs/boochie-boo-1.jpg` (the ONE real photo)
  - `designs/cutout-boochie-v2.png` (clean cutout reference)
- Method precedent: CUT 103 v4 (`episodes/ep01/cut103-terico-shop/` in the
  coordinator worktree) — grid generation, true-boundary re-crop, JPEG-q95
  stills, image2 fixed-framerate encode, DIFF report.

## Generation
- Tool: built-in image generation (`media.generate_image`), CUT 101 v4 route.
- Horde: attempted 2026-11-14 ~19:45 CT (grid A1, Animagine XL 3.1) — FAILED
  HTTP 403 KudosUpfront (63.28 kudos needed vs 25.0 held, account
  Mhvnsnt#544274). Switched per route-switching law; no purchase, no kudos buy.
- Gemini: 403 — NOT used. Leonardo/Kaggle: not needed (built-in route worked).
- Every generation conditioned on the v1 sheet + face-ref as likeness-only
  references; every grid/key eye-gated at full size (see GATE-REPORT.md).
- No interpolation, no AI inbetweeners (ToonCrafter/AnimeInbet/EISAI/RIFE
  banned), no Blender renders in the cut, no PIL composite frames, no puppet
  rig (the `episodes/ep01/boochie-puppet/` in the repo was NOT used).
- Grids: 26 generated (A1–A6, B1–B12 + B2-r2, C1–C5 + C2-r2, D1–D4) + 2
  failed-and-kept (B2 v1, C2 v1). Keys: K1–K5. BG plate: 1.
- Max 2 rounds per grid (CUT 103 rule). B2-r2 fixed the double bubble;
  C2-r2 did not (double bubbles persist) — closed without C2.

## Crop / assembly
- `crop104.py`: per-grid TRUE boundaries from `detect_borders104.py`
  (0.7 + 0.5/0.3 scans) + strict per-row-band scan + viewed layouts +
  red-line overlay proof for the mixed grids. 6px trim inside each border.
  306 cells cropped (26 grids: 23×12 + B6 10 + B7 10 + D3 10).
  Automated seam check on all 306 cells: 0 flagged.
- `assemble104.py`: 271 stills JPEG q95 (quota wall blocks PNG), image2
  fixed -framerate 24, one frame file per output frame, libx264 crf 18.
- `make_glint.py`: coin-glint SFX synthesized from scratch with numpy
  (inharmonic partials + shimmer + snap tick), 1.0s @44.1kHz mono, placed
  f457–480 via -itsoffset 19.0s at mux. Stand-in; no library pull.
- VOX-BOOCHIE: MISSING_CLIP — no held voice reference; lines are [PH].

## Standing gaps (carried, not fixed by this lane)
- `docs/production/PREPRODUCTION-PIPELINE.md` DOES NOT EXIST in the repo.
- Boochie full body is extrapolation from his ONE portrait photo.
- "6'1"" height on the body sheet is generator-invented, NOT canon.

## Files in this workdir
- PREPRO.md, CHECKPOINT.md, FRAME-MAP.md, GATE-REPORT.md, DIFF-REPORT.md,
  NOTES.md, PROVENANCE.md, README.md, SHA256SUMS
- keys/ (5 webp originals + 5 PNG conversions), grids/ (28 webp originals),
  drawings/douga/cells/ (306 PNG cells), stills/ (271 JPEG), frames/
  (528 symlinks), sfx/coin-glint.wav, timesheet.csv, concat.txt,
  frame_stills.txt, dreamgirl_ep01_cut104_v1.mp4
- Scripts: horde_gen.py, detect_borders104.py, crop104.py,
  make_contact_sheets104.py, assemble104.py, make_glint.py, diff_report.py
  (copied/adapted from CUT 103 where noted).
