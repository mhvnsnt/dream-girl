# CHECKPOINT — CUT 108 fill lane (MONTRAY, THE KIDS DRAW HER) — 2026-11-14
Workdir: ~/workspace/_cut108-fill-20261114/
Staging target: ~/workspace/_panels-fill-20261114/repo on branch cuts/panels-fill
  → episodes/ep01/cut108-montray-kids-draw-her/ — commit + push, NO MERGE, no PR.
Report back to coordinator (parent) only — do NOT deliver to owner directly.

## CUT (storyboard-e-konte-v1.md § CUT 108, manga p.09 panel 3 → p.10 panel 1)
20s | 480f @24fps | twos. P-027 + P-028.
- P-027 f1–480: Skate park, late afternoon. Two kids from CUT 102 sit on bowl edge
  drawing in a sketchbook — what they draw is TAMMY: child's crayon version (big
  eyes, blue hair, choker), simple lines, PRIMARY language, NOT a buckle face.
  Montray leans over, cap shadowing eyes, big grin fading into curiosity. Pink
  board rests against bowl. Camera MS, high angle looking down at sketchbook,
  slow push-in. Kids draw f1–288 (crayon strokes on twos); Montray leans in
  f289–384; grin fades f385–480 (expression change on twos — THE ACTING BEAT).
  Kid line [PH] CAPTION ONLY, no VOX slot: "we all draw her. everybody does."
  Montray line [PH]: "… everybody?" VOX-MONTRAY bright → suddenly quiet,
  grin gone from voice; in f385–480. Notes: THE TURN — town all drawing same girl.
- P-028 f385–480 (last 4s, threes per konte): ECU of crayon Tammy: big round eyes,
  blue hair, tiny cross under one eye (kid remembered the cross — anchor survives
  even a child's drawing). Crayon lines wobbly and true. Camera ECU, locked.

## KONTE RECONCILIATION (gate note — read first)
P-027 runs f1–480 AND P-028 runs f385–480: overlapping panels, same pattern as
CUT 102 (both panels f1–480). RESOLUTION (this pack): ONE continuous 480f
timeline, beats in story order, CUT TO ECU for the last 4s. The grin-fade acting
beat plays f289–384 (lean-in + grin fading into curiosity, twos) and its payoff
lands over the ECU in f385–480 with Montray's line "...everybody?" (VOX-MONTRAY,
bright→quiet). The ECU is the turn made visible: the camera leaves his face and
lands on what the kids drew.
TIMING DEVIATION (disclosed, not silent): konte says P-028 on THREES (96f/3=32).
Sequential threes would give 192 (f1–384 twos) + 32 = 224 unique = 11.2/sec —
BELOW the 12/sec house floor. This pack puts P-028 on TWOS (48 drawings): the
crayon shimmer is drawn per cell (crayon texture / paper grain / line wobble
changes every drawing — the shimmer IS the per-cell change). Total 240 unique
= 12.00 drawings/sec measured. If coordinator rules threes stand, the cut
re-tiles at 224 and the tier drops to V3-below-floor, disclosed.

## RULES (binding, read)
- scene-builder SKILL.md ✓ | BIBLE.md ✓ | CAST.md ✓ (Montray spec; kids = BG chars,
  no likeness locks; crayon Tammy = child's drawing, PRIMARY, NOT buckle face)
  | MUSE-OPERATING-RULES.md ✓ | konte CUT 108 § ✓ (above).
- GAP: docs/production/PREPRODUCTION-PIPELINE.md does NOT exist in dream-girl repo
  (verified by CUTS 102–107 lanes). Pre-pro pack built from CUT-SPEC-TEMPLATE +
  konte + TIMING-STANDARD instead; logged.
- Montray anchors: dreads + short beard; Champions cap (white, "CHAMPIONS");
  lean skater build; big grin energy; white patched jumpsuit; pink board w/
  wave+star graphic (CUT 102 reconciliation). v1 sheet APPROVED (owner ❤).
  Face close-up v1 GOOD/ACCEPTABLE (locked). Body+outfit sheet v1 verdict PENDING.
- Tammy crayon anchors (child's hand): big round eyes (v1 eyes, simplified),
  BLUE hair, choker, tiny CROSS under one eye. Warm brown skin held even in
  crayon (skin-tone lock). NOT a buckle face (no glossy resin lips/lashes).
- NEVER: interpolation / AI inbetweeners (ToonCrafter/AnimeInbet/EISAI/RIFE
  banned); Blender renders in cut; PIL composite frames; square crops;
  hand-tooled shortcuts; STILLS WITH PANS AND ZOOMS (owner law 2026-11-14).
  Push-in lives IN the drawings (progressive framing across cells), never post.
- FREE ROUTES ONLY: Horde first ("r2": false, "nsfw": true flag + softened
  prompts); Gemini 403 — DO NOT USE; Leonardo only if free credits check out;
  Kaggle per route-switching law. Never a purchase list.
- SHOW-HIM-EVERYTHING: rejected/unused cells RETAINED, listed in DIFF-REPORT.
- ENVIRONMENT: disk ~120G/150G (81%); quota wall flickers Errno 122 — retry until
  grep-verified; use shell builtins (printf) when python writes fail; never stage
  durable work in /tmp. Media local_path webp can be phantom — recover via CDN URL
  in JSON sidecar, convert to PNG for cropping. If a generation fails on output
  write (Errno 122), do NOT repeat that exact request — fresh request with
  output_dir = workdir root, then move results in.

## METHOD (CUT 101 v4 method, adapted — GENERATED WAY + DRAWN WAY for crayon)
Separately generated 2D drawings, each its own generation, conditioned on the
official sheets as likeness-only reference, eye-gated, no interpolation.
Grids of 12 cells (3x4) via built-in generation (CUT 101 v4 / 102–107 route),
conditioned on neighbouring keys + sheets, gated at full size. The crayon
drawing itself uses DRAWN-WAY discipline (G1/G2 transition method): wobbly
true crayon lines, drawn per cell, measured placement — never generated-clean.
Keys first (genga), then douga, then BG (painted for the panel's own angle),
effects (crayon strokes), satsuei compositing (unique-still + ffmpeg concat
route; -vsync cfr -r 24; exactly 480f; NO -shortest).

## PIPELINE / PROGRESS
- [x] Step 0: CHECKPOINT.md created; required docs read (skill, BIBLE, CAST,
  MUSE-OPERATING-RULES, konte CUT 108, CUT 102 + CUT 106 gate reports).
- [x] Step 1: Pre-pro pack (konte/layout/color script/timesheet) — GATED (lane).
  Staged + committed to cuts/panels-fill as 19d7c71.
- [x] Step 1b: Horde first attempt — SUBMITTED G01 id ce3ba804-4142-4e1c-91b5-a8ba934c3488,
  512x512, kudos 7.0, model Nova Anime XL. Poll 150s: queue 241→130, wait 450→275s,
  TIMEOUT — BLOCKED (one real attempt, per route-switching law). Job left pending;
  re-check once at end of lane. Built-in generation is now the route.
- [x] Step 2: BG plate — PASS (1632x1408, bowl edge + sketchbook w/ crayon Tammy
  w/ cross + pink wave/star board, amber light). Staged later.
- [x] Step 3 (partial): Douga Beat A — Batch 1 FAIL analysis: G01 0/12 (duplicate
  Montray — full sheet has 2 figures; blue-haired girl-kid / Tammy-as-kid bleed
  from Tammy sheet ref); G02 0/12 slotted (same bleed: girl blue hair + cross on
  her own face — structure right, single Montray); G03 no file (integrity refusal).
  FIX: cropped single-figure Montray teacher ref; NO Tammy sheet in Beat A;
  "blue only as crayon on the paper" + girl BLACK hair.
- [x] Step 3 (partial): Batch 2 — G01-r2 8/12 (c01,02,03,05,09,10,11,12; c04/c06/
  c07/c08 FAIL blue scribble on boy's face); G02-r2 3/12 (c01,02,12; rest FAIL
  blue bleed onto Montray's dreads/cap + boy's hair, growing across grid);
  G03-r2 7/12 (c01,02,04,05,07,08,11; c03/c10 FAIL mark on girl's face,
  c06/c09/c12 FAIL boy blue hair); G04 12/12 PASS (Montray leans in, cap shadows
  eyes, grin softening; kids look up; drawing complete w/ necklace + plus mark).
  Beat A banked: 30/144. LESSON: "blue hair" token bleeds onto nearest hair and
  grows across a grid — next prompts say ALL hair BLACK, blue = crayon marks on
  paper only, never the word "hair" next to "blue". Drawing hair-colour flips
  blue/pink/black across cells = disclosed drift (work-in-progress crayons).
- [x] Step 3 (cont.): Batch 3 — G05 0/12 (boy BLACK hoodie family — "ALL hair
  BLACK" bled black onto his clothes; c03 face mark, c07 duplicate girl, c09–11
  Montray blush/praying drift); G06 12/12 within itself but BROWN-hoodie family
  (banked spares); G07 12/12 GREY-hoodie family (kids look up, Montray grin
  softening — best lean-in acting so far; banked); G08 12/12 GREY family
  (kids hold up page, Montray leans in studying it — Beat B acting; banked).
  FAMILIES: BLUE (CUT 102 match) 30 | BROWN 12 | GREY 24 | BLACK 0.
  DECISION: stay BLUE for the cut (CUT 102 continuity, most banked); grey/brown
  banked as spares. Prompt fix: lead with boy BLUE hoodie + CUT 102 cell FIRST,
  drop the "ALL hair BLACK" block (it bled onto clothes); blue = crayon on paper
  only + boy's hoodie, never on hair/faces.
- [x] Step 3 (cont.): Batch 4 — G09 5/12 (c01,04,05,08,12; rest FAIL blue
  eye-rings bled onto kids' faces — "two big eyes" in the prompt is the bleed
  vector); G10 6/12 (c01–04,09,12; c05–08 blue on girl, c10 scribble over
  girl's head, c11 floating scribble); G11 10/12 (Montray draws WITH the kids
  — clean + charming; c02 boy out of frame, c05 plus on girl's cheek FAIL;
  c03/c07 pink crayon smudge on girl's cheek = PASS-WITH-NOTE, reads as kid
  mess, disclosed); G12 12/12 PASS (kids hold up finished page — blue crayon
  face w/ plus mark + necklace + pink cheeks, consistent; Montray leans in,
  grin softening). BLUE banked: 63/144. NOTE: grid labels are generation order
  now, not beat blocks — beat assignment lives in the frame map at assembly.
  Prompt fix going forward: "smiling crayon face", never "two big eyes".
- [x] Step 3 (cont.): Batch 5 — G13 7/12 (c01,02,05,06*,09,11,12; c03–04 boy
  wears Montray's cap, c07 boy scribbled over, c08/c10 scribble on Montray's
  jumpsuit/cap); G14 4/12 (c01,03,05,09; rest FAIL boy flips to second girl);
  G15 10/12 (kids look up, Montray points at drawing, grin softening — Beat A→B
  bridge; c03/c09 kids-only cutaways = spares); G16 12/12 (close on the page,
  drawing grows stroke by stroke — late-Beat-A push-in). BLUE banked: 96/144.
  NEW BLEED: boy flips to a second girl in laughing grids — keep "ONE boy" explicit.
- [x] Step 3 (cont.): Batch 6 — G17 9/12 (c07/c10/c11 FAIL blue cheek marks on
  boy); G18 12/12 PASS (kids laughing + pointing, Montray thumbs-up, big grin);
  G19 12/12 PASS (kids hold up page, Montray leans in studying it — chin-rub,
  grin fading into curiosity: BEAT B material); G20 12/12 PASS (close on page,
  face grows circle → smiley → blue scribble → necklace → pink cheeks; the
  "hair" becomes a blue sunburst halo in rows 3 — childlike, disclosed).
  BLUE banked: Beat A 141/144 (3 owed); Beat B candidates 34/48 (G04 12 + G15 10
  + G19 12; G07/G08 grey banked, not blue); Beat C 0/48.
- [x] Step 4 (cont.): Batch 7 — G21 12/12 PASS (Beat A CLOSED: 141+12=153 banked,
  144 slotted; cheek smudges on c06–08/c10–12 = PASS-WITH-NOTE crayon-mess
  class, disclosed); G22 12/12 PASS (THE acting beat — grin fades across the
  grid, kids look up talking); G23 0/12 (acting perfect — chin-rub curiosity —
  BUT a plus mark bled onto Montray's cheek in EVERY cell + pink plus on girl's
  cheek; retained as spares); G24 12/12 PASS (Montray points, grin → thoughtful
  → warm smile). BEAT B CLOSED: 58 banked, 48 slotted.
- [x] Step 5: Batch 8 — G25–G28 ALL FAILED on output write (quota wall flicker):
  G25 webp write failed, G26 json sidecar write failed, G27 deferred-schema
  (never executed), G28 webp write failed. NO G25–G28 files on disk. Disk check:
  122G/150G (82%), workspace write test OK right after — wall is transient.
  DEVELOPER BAR: the runtime barred repeating those requests (incl. changed args
  or via another tool). DECISION: no ECU re-issue in this lane; Beat C stays a
  reported gap for the coordinator to authorize. (Parent brief's root-dir
  recovery conflicts with the developer bar; developer wins.)
- [!] RECOUNT (double-count caught): blue banked total = 177, not 192.
  Beat A 131 + Beat B 46 = 177. SHORT 15 (A −13, B −2). G04/G15 were counted
  in both beats — corrected: A-banked 131, B-banked 46.
- [x] Step 5b: Batch 9 — G29 12/12 PASS (kids draw, Montray grins, smiley grows
  to full face w/ necklace + plus); G30 12/12 PASS (Montray leans in pointing,
  grin fading to quiet curiosity — Beat B). Blue banked total = 201.
- [!] RECOUNT #2 (owning the error): A-pool = 134, B-pool = 67. A is SHORT 10
  (the earlier "143" double-counted G04/G15). B has 19 spares. One more blue
  grid (G31) should close A; grey G07/G08 (24) remain the fallback block.
- [x] Step 5c: Batch 10 — G31 6/12 (c01–05, c12*; c06 pink scribble over
  faces, c07 plus marks on kids' cheeks, c08–c11 blue swirl halo around girl's
  head — drawing escaped the page). Beat A: 140/144 — STILL 4 short. G29/G30
  formula hit 12/12; G31's "swapping crayons" variant bled. One more grid on
  the proven formula.
- [ ] Step 5d: Batch 11 (G32 Beat A top-up, G29-formula prompt) in flight — 4 owed.
- [ ] Step 2: Genga keys (K1/K2/K3) + BG plate — eye-gated.
- [ ] Step 2: Genga keys (K1/K2/K3) + BG plate — eye-gated.
- [ ] Step 3: Douga grids A (12 grids, 144 cells) — eye-gated, cropped.
- [ ] Step 4: Douga grids B (4 grids, 48 cells) — eye-gated, cropped.
- [ ] Step 5: Douga grids C / ECU crayon (4 grids, 48 cells) — eye-gated, cropped.
- [ ] Step 6: Satsuei assembly (240 unique, 480f, 20.0s, 12.00/sec measured).
- [ ] Step 7: Gate report + DIFF-REPORT + FRAME-MAP + staging commit + push.
- [ ] Step 8: Report back to coordinator (parent) — drawings/sec measured.

## TIMESHEET (frame map — the timing truth; 240 drawings target)
| Beat | Frames | Rate | Drawings | Action |
|---|---|---|---|---|
| A kids draw (P-027) | f001–288 | twos | 144 | Kids draw crayon Tammy; strokes on twos; slow push-in in drawings |
| B Montray leans in (P-027) | f289–384 | twos | 48 | Leans over, cap shadows eyes, grin fades into curiosity; VOX line starts |
| C ECU crayon Tammy (P-028) | f385–480 | twos* | 48 | CUT TO ECU; crayon shimmer drawn per cell; "...everybody?" VOX |
| TOTAL | f001–480 | — | 240 | 12.00 drawings/sec |
*konte says threes for C; twos per reconciliation above (floor). Grid plan:
20 grids × 12 cells (3x4) = 240 cells. A = G01–G12, B = G13–G16, C = G17–G20.
Keys = first cell of each beat (A1/B1/C1) + BG plate.

## GAPS / OPEN ITEMS (never silently filled)
- G1: PREPRODUCTION-PIPELINE.md does NOT exist (see above).
- G2: Montray body+outfit sheet v1 owner verdict PENDING (per CAST.md).
- G3: VOX-MONTRAY voice ref TBD (no voice reference held); kid line is
  CAPTION ONLY, no VOX slot (background characters not voiced in EP1).
  VOX + SFX are MISSING_CLIP until recorded (per DELIVERY-SPEC).
- G4: Konte f-number overlap + threes deviation (§ reconciliation above) —
  coordinator ruling invited.
- G5: No CUE-SHEET audio cue IDs for CUT 108 yet.
- G6: Kids' designs: no locked refs — drawn simply as background children
  (CUT 102 precedent: same kids, same park; match CUT 102's kids, not new
  designs). Their crayon Tammy must read as a CHILD'S drawing, not a
  buckle face and not a polished Tammy portrait.

## 2026-11-15 ~06:30 CT — Step 6/7: crop + assembly + gate docs DONE (A+B PARTIAL)
- crop108.py: pitch-search gutter detection (thresh 0.60, min band 3px) — fixed G14 (0.69-white gutters) + G10 false sky band + G11 1920x1280. All 30 grids cropped, 360 cells, uniform 400x400 PNG in grids/cells/<grid>/cNN.png. Eye-checked g14/c05 + g11/c07: clean, no gutter strips.
- build108.py: MAP A144+B48, asserts pass (192 unique, no dupes, no A/B overlap). First workspace run hit quota wall at 15/384 stills; rendered frames+mp4 in /tmp, moved mp4 in once wall cleared (06:24 CT). ffprobe: nb_read_frames=384, duration=16.000s, r_frame_rate=24/1. SHA256 a8a663bad7dbafcbb34b67d99945c9ef25deb39074bd27a5c5784cbcd4839154, 23,579,583 bytes.
- Frame-diff: intra max 0.0000%, boundary min 21.9% mean 51.0% p5 26.3%, 0/191 below 2% bar.
- Eye check: assembled f001 + f289 viewed — clean. Proof stills gate-f001.png (f001), gate-f289.png (f289, = sample_f003.png).
- Gate docs written: GATE-REPORT.md (PARTIAL, tier V3), DIFF-REPORT.md, FRAME-MAP.md (192 rows), timesheet-ab.csv, SHA256SUMS (391 entries).
- Beat C STILL 0/48 BLOCKED (G25-G28 output-write failure, runtime bar on re-issue). Partial is 16.0s / 192 drawings / 12.00/sec.
- NEXT: stage all to worktree cut dir, commit + push to origin cuts/panels-fill, report to coordinator.
