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
- [ ] Step 1: Pre-pro pack (konte/layout/color script/timesheet) — GATED (lane).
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
