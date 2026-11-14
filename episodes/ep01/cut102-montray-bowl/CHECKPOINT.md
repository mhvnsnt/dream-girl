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
  OWED Beat A: 9 drawings (f079–f096) → replacement grid G-A-r2.
- [ ] Step 3 (owed): G-A-r2 + G05–G10 (B, 72) + G11–G13 (C, 36) + G14–G16 (D, 36)
  + G17–G20 (E landing ones, 48) + G21–G22 (F, 24) = 18 grids owed.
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
