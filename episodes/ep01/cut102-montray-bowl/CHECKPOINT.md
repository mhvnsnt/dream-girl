# CHECKPOINT — CUT 102 fill lane (MONTRAY, THE BOWL) — 2026-11-14
Workdir: ~/workspace/_cut102-fill-20261114/
Staging target: ~/workspace/_panels-fill-20261114/repo on branch cuts/panels-fill
  → episodes/ep01/cut102-montray-bowl/ — commit + push, NO MERGE, no PR.
Report back to coordinator (parent) only — do NOT deliver to owner directly.

## CUT (storyboard-e-konte-v1.md, manga p.06 panel 3 → p.07 panel 1)
20s | 480f @24fps | twos, impact on ones. ~264 drawings (240 twos + 24 extra landing ones).
- P-018 f1–480: skate park morning. Montray white patched jumpsuit + Champions cap,
  arms open teaching two kids (#universityofskate, simple BG chars, no likeness locks).
  Pink board leans on bowl lip. Steps on f1–120; stance demo f121–288 (grin builds);
  pushes off f289–480 (board rolls). Line [PH]: "like this — knees soft, eyes up.
  the board does the scared part for you." VOX-MONTRAY teacher-warm f121–288.
  SFX wheels on concrete f289–480. Camera wide → MS tracking, pan right, multiplane
  park BG with overscan.
- P-019 f1–480 (continuous, second half): mid-trick at bowl lip (echo v1 sheet):
  airborne, shirtless under open jumpsuit top, dreads flying, board under feet,
  CAP STAYS ON. Kids watch below cheering. Camera low angle tracking arc
  (pan up f1–240, tilt down f241–480). Rise f1–144 twos; air f145–288 (hold +
  hair/board moving); land f289–384 (ONES f289–336 = 48 drawings, twos after);
  roll away f385–480. Line [PH]: "SEE?!" VOX-MONTRAY triumph/breathless f337–384.
  Kids cheer SFX f289–384.

## RULES (binding, read)
- STANDING OWNER LAW (2026-11-14, coordinator relay — no exceptions): NEVER make
  anything with stills with pans and zooms unless the owner explicitly says he
  wants V1 or specifically asks for stills with pans and zooms. Stills with
  pans/zooms are V1 language — almost worse than V1, like Microsoft Word
  slideshows. (The AMV v4 lane wasted a whole pass on zoompan stills and the
  owner rejected it.) CUT 102 panels are REAL drawings and REAL motion only
  (generated drawings per CUT 101 v4 method, or drawn per G1/G2 method), never
  a still with a zoom or a pan standing in for movement. If a panel cannot be
  made as real drawings/motion, STOP and report the exact blocker — never reach
  for zoompan as a shortcut. COMPLIANCE IN THIS LANE: every frame of CUT 102
  is a separately generated drawing (grids of 12, each cell its own drawing,
  eye-gated); assembly holds each drawing static for its 2-frame (or 1-frame)
  exposure with NO post pan/zoom/slide — the "pan right / pan up / tilt down"
  in the konte lives IN the drawings (progressive framing across successive
  generated cells), never as a post move over a still. Blurred-fill pillarbox
  (CUT101 v4 route) is a static composite frame, not a move. No Ken Burns, no
  zoompan, no slide — ever, in this cut.
- scene-builder SKILL.md ✓ read | BIBLE.md ✓ read | CAST.md ✓ read (Montray spec)
  | MUSE-OPERATING-RULES.md ✓ read | REAL-DRAWINGS-AND-LIKENESS-LAW.md ✓ read
  | konte CUT 102 § ✓ read.
- GAP: docs/production/PREPRODUCTION-PIPELINE.md does NOT exist in dream-girl repo
  (searched whole repo + worktree, 2026-11-14). Pre-pro pack built from
  docs/production/templates/ + konte + CUT-SPEC-TEMPLATE instead; flagged to coordinator.
- Montray anchors: dreads + short beard; Quickie Mart cap (Champions cap per konte);
  lean skater build; big grin energy. v1 sheet APPROVED (owner ❤ 2026-11-10).
  Face close-up v1 GOOD/ACCEPTABLE (locked). Body+outfit sheet v1 verdict PENDING.
  Puppet pieces exist but are square-cropped + UNAPPROVED — NEVER use.
- NEVER: interpolation / AI inbetweeners (ToonCrafter/AnimeInbet/EISAI/RIFE banned);
  Blender renders in cut; PIL composite frames; square crops; hand-tooled shortcuts.
- FREE ROUTES ONLY: Horde first ("r2": false, "nsfw": true flag + softened prompts);
  Gemini 403 — DO NOT USE; Leonardo only if free credits check out; Kaggle per
  route-switching law. Never a purchase list.
- ENVIRONMENT: disk 120G/150G (81%); quota wall flickers Errno 122 — retry until
  grep-verified; never stage durable work in /tmp. Local CPU image-gen dead on RAM —
  generation remote (Horde/Kaggle) only.

## METHOD (CUT 101 v4 method, adapted)
Generated way: separately generated 2D drawings, each its own generation,
conditioned on Montray official v1 sheet as likeness-only reference, eye-gated,
no interpolation. CUT101 v4 used grids of 12 (3x4) via built-in generation,
conditioned on neighbouring keys + sheet, gated at full size. For CUT 102 the
free route is Horde (built-in gen availability TBD — check media namespace);
grids of 12 per beat, keys first (genga), then douga, then BG (painted for the
panel's own angle), effects, satsuei compositing (unique-still + ffmpeg concat
route per CUT101 v4 assembly lesson; -vsync cfr -r 24; exactly 480f).

## PIPELINE / PROGRESS
- [x] Step 0: CHECKPOINT.md created; required docs read.
- [x] Step 1: Pre-pro pack (konte/layout/color script/timesheet) — GATED (lane).
  prepro/CUT-SPEC-102.md + timesheet.csv. Konte f-number conflict resolved
  (§1 of spec: single 480f merged timeline, 264 drawings, 13.2 dps target).
- [x] Step 2 (partial): Genga/keys — Beat A keys are G01 c01 + G02 c01 + G03 c03 + G04 c01.
- [x] Step 3 (partial): Douga Beat A — grids G01–G04 generated (built-in route),
  eye-gated (GATE-REPORT-DOUGA-A.md), cropped to 48 cells (464x408).
  LANDED 39/48 Beat A drawings; 7 Beat B spares banked (G04 c05–c11).
  G-A-r2 generated 2026-11-14 ~23:05 CT, eye-gated 10/12 usable (c03–c11 →
  f079–f096, c12 banked spare; c01–c02 UNUSED — board not under both feet).
  BEAT A COMPLETE: 48/48.
- [x] Step 3 (partial): Douga Beat B — G05–G08 generated, eye-gated
  (GATE-REPORT-DOUGA-B-partial.md), cropped to 464x408 cells.
  G05 10/12 (c03–c12), G06 12/12, G07 10/12 (c03–c12), G08 10/12 (c03–c12).
  Beat B LANDED 49/72 (f097–f194). OWED: f195–f240 (23 drawings) → G09 + G10.
  FAILURE MODE: full-grid reference reproduces its c01–c02 step-on panels in
  every new grid. FIX (applied for G09/G10): single good stance cell
  (grids/cells/g06/c03.png) as reference.
  Total usable cells: 97 (48 A + 49 B) + 8 spares banked.
- [ ] Step 3 (BLOCKED — see below): G09 + G10 (B, f195–f240, 23 drawings).
  BLOCKER 2026-11-14 ~23:20 CT: both media.generate_image calls failed at
  spool-open: O_TMPFILE in grids/ → Errno 122 Disk quota exceeded (28G free
  on disk; quota wall currently ACTIVE in grids/ only — O_TMPFILE works in
  ~/workspace and in the workdir root, fails in grids/). No G09/G10 output
  exists anywhere. Per failure notice, G09/G10 requests must NOT be re-issued
  by this lane (not even with changed output_dir / another endpoint) — they
  await coordinator re-authorization. Independent grids (G11–G22) MAY still
  be generated, using output_dir = workdir root (spool-OK) and moving the
  result into grids/ afterwards.
- [ ] Step 3 (owed): G11–G13 (C, 36) + G14–G16 (D, 36) + G17–G20 (E, 48)
  + G21–G22 (F, 24) = 16 grids owed + G09/G10 blocked (2 grids).
- [ ] Step 4: Line/color + BG plates + effects (dust, motion lines).
- [ ] Step 5: Satsuei composite → 480f/20.0s/24fps 1920x1080 mp4 → safety check → own-eyes gate.
- [ ] Step 6: Stage to cuts/panels-fill (episodes/ep01/cut102-montray-bowl/), commit + push, NO MERGE.
- [ ] Step 7: Report to coordinator with drawing count + drawings/sec MEASURED.

## LOG
- 2026-11-14 ~16:30 CT: lane spawned. Checkpoint created. Docs read.
- 2026-11-14 ~16:35 CT: Pre-pro pack written + lane-gated (prepro/CUT-SPEC-102.md,
  timesheet.csv). Konte f-conflict resolved to single 480f merged timeline.
- 2026-11-14 ~16:37 CT: Horde route attempted FIRST (per brief): key verified
  (Mhvnsnt#544274, 25 kudos); endpoint corrected to /api/v2/generate/async;
  403 root-caused: >854px requests need kudos upfront (1024x1280 = 21.6 kudos;
  22 grids = 475 kudos vs 25 balance). 512x512 proven end-to-end (test job
  finished + downloaded). ROUTE-SWITCH per law: built-in generation (CUT 101
  v4 method). horde_grid.py kept (fixed: correct endpoint, check/status poll,
  base64 download) for small-size use.
- 2026-11-14 ~16:38 CT: STANDING OWNER LAW received (coordinator relay):
  NO-STILLS-WITH-PANS-AND-ZOOMS — added to checkpoint; also landed in
  AGENTS.md (file-watcher diff). Lane already compliant (real drawings only);
  assembly holds drawings static, framing moves live IN the drawings.
- 2026-11-14 ~16:45 CT: Grids G01–G04 generated (built-in, v1 sheet as ref),
  eye-gated, cropped to 48 cells (464x408, 4x3 layout measured). Beat A 39/48
  landed; G03 c01–c02 UNUSED (black-pants wardrobe break); G04 c05–c11 banked
  as Beat B spares. GATE-REPORT-DOUGA-A.md written. Staging WIP to branch now.
- 2026-11-14 ~16:50 CT: WIP 1 committed (43d15dc) + PUSHED to origin/cuts/panels-fill
  (verified: 66 files under episodes/ep01/cut102-montray-bowl on origin).
  NO MERGE. Cut NOT finished: Beat A 39/48, 19 grids owed (G-A-r2 + G05–G22),
  no assembly yet, drawings/sec not measurable until the 480f file exists.
  RESUME POINT: generate G-A-r2 first (prompt must stress WHITE JUMPSUIT FULLY
  + board under feet in EVERY panel + hold MS framing), then G05–G10 (Beat B,
  7 spares banked), G11–G22, DIFF-REPORT, assembly, safety check, own-eyes gate.

- 2026-11-14 ~23:05 CT: G-A-r2 generated (built-in), eye-gated 10/12 (c03–c11 →
  f079–f096). BEAT A COMPLETE 48/48. PIPELINE NOTE: media tool's local_path
  webp is a phantom dir entry (open() fails ENOENT) — recover via the CDN URL
  in the JSON sidecar (curl -o <NAME>.webp), then convert to PNG for crop.py.
- 2026-11-14 ~23:15 CT: G05–G08 generated, eye-gated (GATE-REPORT-DOUGA-B-
  partial.md), cropped. Beat B 49/72 (f097–f194). G06 returned 1792x1344 —
  cropped via detected gutters (height center-crop 408 + width resize 464).
  Step-on repeat failure mode logged; fix = single-cell reference for G09/G10.
- 2026-11-14 ~23:20 CT: G09 + G10 generation FAILED (both) — media spool
  O_TMPFILE in grids/ → Errno 122, quota wall ACTIVE in grids/ only (28G free;
  spool-OK in ~/workspace + workdir root). No output exists. Per failure
  notice, G09/G10 must NOT be re-issued by this lane — awaiting coordinator
  re-authorization. Independent grids (G11–G22) may proceed with output_dir =
  workdir root, then move result into grids/.
- SHOW-HIM-EVERYTHING LAW (owner 2026-11-14 ~17:07 CT, landed in AGENTS.md):
  rejected/unused cells are RETAINED and must be SHOWN to the owner with an
  honest read — never silently discarded. Unused cells stay in grids/cells/
  and are listed in DIFF-REPORT for coordinator handoff.
- 2026-11-14 ~23:30 CT: WIP 2 staged (Beat A complete + G05–G08 + gate reports).
