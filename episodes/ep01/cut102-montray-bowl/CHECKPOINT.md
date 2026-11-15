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
- [x] Step 3 (partial): Douga Beats C + D — G11–G16 eye-gated
  (GATE-REPORT-DOUGA-CD.md): C 32/36, D 33/36. Top-ups G-C-r2 + G-D-r2
  generated, cropped, eye-gated (GATE-REPORT-DOUGA-EF.md): C COMPLETE 36/36
  (G-C-r2 c01–c04 → f305–f312), D COMPLETE 36/36 (G-D-r2 c01–c03 → f379–f384).
  Spares banked: G-C-r2 c05–c12 (8), G-D-r2 c04–c12 (9).
- [x] Step 3 (partial): Douga Beats E + F — G17–G22 cropped (G19 1920x1280 via
  crop.py; G20–G22 1792x1344 via crop1344.py, new) + eye-gated
  (GATE-REPORT-DOUGA-EF.md): G17 12/12, G18 11/12 (c01 UNUSED "WHOAH!" text),
  G19 12/12, G20 12/12, G21 12/12, G22 11/12 (c11 UNUSED back view).
  E 47/48 (owed f432, 1), F 23/24 (owed f479–f480, 1) → G-EF-r2 (12 cells,
  use 2). DRAWINGS SO FAR: 239 unique.
- [x] Step 3 (RESUME 3, 2026-11-15 ~00:05 CT): G09 + G10 recovered from
  resume-2 workdir (webps generated ~00:00 CT before the sqlx-pool death),
  converted to PNG, cropped via crop1344.py (1792x1344), eye-gated
  (GATE-REPORT-DOUGA-B-complete.md). G09 PASS 12/12 (single-cell reference
  fix WORKED — no step-on repeat). G10 drawn well BUT cap PLAIN WHITE in
  all 12 (no CHAMPIONS text) vs legible text everywhere else — NOT used for
  the cut, retained per SHOW-HIM-EVERYTHING. G-B-r2 top-up generated
  (ref g09/c03, CHAMPIONS stressed) PASS 12/12, c01–c11 used. G-EF-r2
  generated (refs g19/c06 + g21/c06) PASS; c01 → E f432, c09 → F f479–f480.
  BEAT B COMPLETE 72/72, E COMPLETE 48/48, F COMPLETE 24/24.
  DRAWINGS: 264 UNIQUE — ALL BEATS COMPLETE.
  COUNT CORRECTION (assembly, 2026-11-15): CD + EF gate reports both list
  10 usable G14 cells but count 9 and map G14 to f313–f330 (9 drawings at
  twos). G14 c12 BANKED as spare; D = 9+12+12+3 = 36 holds. See assemble.py.
- [x] Step 4: Line/color + BG plates + effects — cells are complete
  line+color full-scene drawings (own BG per CUT101 v4, one-camera rule);
  dust drawn in landing cells (G17 + G-EF-r2 c01); dreads/board motion
  drawn per cell in P-019. GAP FLAGGED (not a gate fail): spec fx layer
  asked for drawn motion/speed lines on board roll f241–f312 — C-beat
  cells carry no explicit speed lines; roll reads via pose/progression.
  NOT hand-added (no PIL composite frames per lane rules) — flagged for
  coordinator/owner.
- [x] Step 5: Satsuei composite — assembly v3 DONE + LANE-GATE PASS
  (GATE-REPORT-SATSUEI.md). cut102.mp4: 480f / 20.000s / 24fps / 1920x1080 /
  h264, 27,772,358 bytes, sha256 8fa193082452977ba6f637ff086524e1cfd95ecf5cd0d3b153c782845047311a.
  264 drawings = 13.2 drawings/sec MEASURED. Safety check PASS.
  Two own-eyes defects caught + fixed (G-EF-r2 re-crop; G-B-r2b swap).
- [x] Step 6: Stage to cuts/panels-fill (episodes/ep01/cut102-montray-bowl/), commit + push, NO MERGE.
  WIP 3 commit 2f30266 (111 files) + WIP 3b commit 147a8bb (CD + EF gate
  reports missed by WIP 2 staging). Pushed; origin verified = 147a8bb.
  assembly_frames/ intermediates NOT staged (regenerable via assemble.py).
- [x] Step 7: Report to coordinator with drawing count + drawings/sec MEASURED.
  DONE — see final report. Cut lane-gate PASS; coordinator/owner verdict open.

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
- OWNER DIRECTION (2026-11-14 ~17:56 CT, coordinator relay — recorded here):
  the AMV v4.1 round-2 generation method (2D anime true-motion clips, style
  named in every prompt, likeness locked to the reference) is APPROVED for
  episode use too. His words: "we can also use stuff like this for the show,
  for the episodes, as long as we can use it to create accurate scenes and
  likenesses and stuff." So where a panel can be filled accurately with this
  generated-clip method (accurate scene + accurate likeness), that is a valid
  method ALONGSIDE the GENERATED (CUT 101 v4) and DRAWN (G1/G2) methods.
  THE BAR IS ACCURACY + LIKENESS — if a clip cannot hold the scene or the
  likeness, do NOT use it for that panel. Round-2 clips were approved with
  trims (A cut last 2s, F cut first 2s) and called "way better for the
  likeness." This does NOT change episode-order work or the 12 dps minimum
  measured from files. Additional approved option, NOT an order to switch
  mid-flight — keep the current method where it is working; use the clip
  method only where it holds accuracy + likeness. (This lane: CUT 101 v4
  generated-way is working — 162+ drawings landed — so the lane stays on it;
  clip method held in reserve for any beat the grid method cannot fill.)
- 2026-11-14 ~23:30 CT: WIP 2 staged (Beat A complete + G05–G08 + gate reports).
- 2026-11-14 ~23:35–23:40 CT: G11–G22 + G-C-r2 + G-D-r2 generated (built-in,
  output_dir = workdir root). G11–G16 eye-gated (GATE-REPORT-DOUGA-CD.md):
  C 32/36, D 33/36. G-C-r2/G-D-r2 generated as top-ups, cropped to cells.
- 2026-11-14 ~17:48 CT (RESUME 2): WIP 2 VERIFIED pushed (origin
  cuts/panels-fill = 09e2f02, ls-remote match). G19 cropped via crop.py
  (1920x1280); G20–G22 cropped via NEW crop1344.py (1792x1344 gutters:
  rows 449-456/900-908, cols 446-454/894-902/1344-1351; height center-crop
  408 + width resize 464). G17–G22 + G-C-r2 + G-D-r2 eye-gated
  (GATE-REPORT-DOUGA-EF.md): C COMPLETE 36/36, D COMPLETE 36/36,
  E 47/48 (G18 c01 "WHOAH!" text UNUSED), F 23/24 (G22 c11 back view
  UNUSED). DRAWINGS: 239 unique. Owed: B 23 (G09+G10) + E 1 + F 1 (G-EF-r2).
- 2026-11-14 ~17:56 CT OWNER DIRECTION recorded (see above): AMV v4.1 round-2
  generated-clip method APPROVED for episode use where it holds accuracy +
  likeness — additional option, NOT a switch order. This lane stays on CUT 101
  v4 generated-way (working); clip method held in reserve.
- 2026-11-14 ~17:48 CT: G09/G10 RE-AUTHORIZED by coordinator (output_dir =
  workdir root, single-cell reference grids/cells/g06/c03.png). G-EF-r2 also
  owed (E f432 + F f479–f480).
- 2026-11-15 ~00:00 CT (RESUME 2): lane generated G09 + G10 webps (workdir
  root), then DIED on a transport error (sqlx pool timeout) — infrastructure,
  not a task failure. New work stayed in lane workdir only; branch still at
  09e2f02.
- 2026-11-15 ~00:05–00:15 CT (RESUME 3): G09/G10 recovered from workdir,
  cropped (crop1344.py), eye-gated (GATE-REPORT-DOUGA-B-complete.md):
  G09 PASS 12/12; G10 blank-cap — 0/12 used, retained. G-B-r2 + G-EF-r2
  generated, cropped, eye-gated. ALL BEATS COMPLETE: 264 drawings.
  G14 count correction logged (c12 banked spare; D = 36 holds).
  assemble.py written (full 264-draw frame map, blurred-fill pillarbox,
  twos/ones); first run killed by tool timeout at 51/480 frames — rerun
  with half-res blur + JPG intermediates, detached (pid 21499).
- 2026-11-15 ~00:34 CT (RESUME 3): assembly v1 encoded + ffprobe-verified
  (480f / 20.000s / 24fps / 1920x1080; 264 drawings = 13.2 dps MEASURED).
  Own-eyes gate on extracted frames CAUGHT a defect: G-EF-r2 cells cropped
  with crop.py's G01 gutters carried the title-header margin (white band on
  f432, clipped board). Fixed with crop_ef.py (measured gutters); c01/c09
  re-verified clean at full size. Assembly re-running (pid 42554).
