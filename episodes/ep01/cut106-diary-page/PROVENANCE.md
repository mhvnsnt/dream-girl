# PROVENANCE — CUT 106 (THE DIARY PAGE)
Lane: CUT 106 fill, 2026-11-14/15. Workdir: ~/workspace/_cut106-fill-20261114/.
Staging: ~/workspace/_panels-fill-20261114/repo, branch cuts/panels-fill,
episodes/ep01/cut106-diary-page/. NO MERGE, no PR. Report to coordinator only.

## SOURCES (read first, before production)
- skills/dream-girl-scene-builder/SKILL.md (scene-builder skill)
- docs/BIBLE.md, docs/CAST.md (Quezada anchors: branch mark, full neck tattoo
  w/ throat eye-symbol, septum ring, dreads over face, lettered hands UNREADABLE)
- docs/production/MUSE-OPERATING-RULES.md, TIMING-STANDARD.md, CUT-SPEC-TEMPLATE.md
- episodes/ep01/storyboard-e-konte-v1.md § CUT 106 (P-024) + §7 table + CUT 000D P-009
- G1/G2 family: episodes/ep01/cut001r-tammy-puppet/ (book+hand frames)
- CUT 105 GATE-REPORT.md + PREPRO.md + assemble105.py + crop105.py + horde_gen.py
  (method, lessons: true boundaries, no -shortest, sparse-checkout add)
- GAP LOGGED: docs/production/PREPRODUCTION-PIPELINE.md DOES NOT EXIST in the repo
  (verified by CUT 102/103/104/105 lanes); pre-pro built from CUT-SPEC-TEMPLATE
  + konte + TIMING-STANDARD.

## GENERATION ROUTE
- Horde: ONE real attempt — submitted id cfa6fec7-735f-4d2f-af8e-614da4ed9182,
  512x768, kudos 7.0, model Animagine XL 3.1, queue 232→158, timed out at 120s,
  no file. Route BLOCKED per route-switching law; switched to built-in.
- Built-in generation: 23 calls (BG plate + K1/K2/K3 + 18 grids + C6-r2),
  all landed in the workdir root as media-generation-cut106-*.webp (22 files
  first pass + 1 r2). Gemini 403 — not used. No purchase, no paid route.
- References passed: Quezada v1 sheet
  (designs/media-generation-quezada-character-sheet-v1-0-2cb9ada8-....webp) for
  K1/K2/K3; K1 webp as the page reference for A grids; K2 webp for B grids;
  K3 webp for C grids. Likeness-only references, per CUT 101 v4 method.

## FILES (staged)
- dreamgirl_ep01_cut106_v1.mp4 — 29,544,280 bytes, 432f, 18.000s, 1920x1080,
  h264 + aac; sha256 3cceb3f0fc71643fe3074640f06c427db05c6daeb702ce0d01cd90eaf11e753f
- grids/ — 19 webps (grid-a1..a6, b1..b6, c1..c6, c6r2) + bg-diary-plate.webp
- keys/ — K1/K2/K3 webp + png
- drawings/douga/cells/ — 228 cropped PNG cells (19 grids x 12)
- gate/ — contact-beat-a/b/c1/c2.png (cell contact sheets, re-gate evidence)
- sfx/paper-bend.wav — 529,244 bytes, 6.0s synthesized stand-in (make_rustle106.py)
- PREPRO.md (prepro/), FRAME-MAP.md, timesheet.csv, frame_stills.txt, concat.txt
- GATE-REPORT.md, DIFF-REPORT.md, PROVENANCE.md (this file), README.md, CHECKPOINT.md
- Scripts: horde_gen.py, detect_borders106.py, crop106.py, make_contact106.py,
  assemble106.py, make_rustle106.py
- NOT staged (intermediates, per CUT 104/105 precedent): stills/ (216 JPEGs,
  rendered via a /tmp symlink during the quota-wall outage) + frames/ (432 symlinks).
  The mp4 is reproducible from assemble106.py + cells + keys.

## ASSEMBLY NOTES
- Map verified in-script: 216 entries, 432f, 216 unique, 12.00 unique/sec, 0 holds.
- Key-render fix: first encode center-cropped keys (105 precedent) and clipped the
  caption; keys re-rendered fit-within-1080 like cells; assemble106.py patched to
  match the shipped render; f001/f145 re-verified with caption fully legible.
- Quota wall: /home/hatch writes blocked intermittently (Errno 122, ~28G free) —
  stills rendered via /tmp symlink, mp4 encoded in /tmp and copied in after clear.
  assemble106.py patch write also failed twice on the wall, landed on retry.
- SFX mux: -itsoffset 12.0 (f288), -t 18, NO -shortest. VOX-DIARY MISSING_CLIP.

## OPEN ITEMS (for the owner / coordinator)
- Tier call: this lane gates V3 (see GATE-REPORT.md); owner decides V3 vs V4.
- Sketch-hand letters: DREAM/RAGE (A/B) vs WAIT/FEAR (C) — invented, drifting;
  needs an owner/coordinator call (accept a family, or a fix pass).
- M-106: hand identity (NOT Tammy's) — flag if the script names the holder.
- VOX-DIARY voice: no voice ref exists; caption is [PH] only.
