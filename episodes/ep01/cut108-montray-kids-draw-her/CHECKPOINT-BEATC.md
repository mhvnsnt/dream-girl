# CHECKPOINT — CUT 108 Beat C follow-up lane (P-028 ECU) — 2026-11-15
Workdir: ~/workspace/_cut108-beatc-20261115/
Staging target: ~/workspace/_panels-fill-20261114/repo on branch cuts/panels-fill
  → episodes/ep01/cut108-montray-kids-draw-her/ — commit + push, NO MERGE, no PR.
Report back to coordinator (parent) only — do NOT deliver to owner directly.

## INHERITED STATE (read first)
- CUT 108 fill lane CHECKPOINT.md + GATE-REPORT.md + FRAME-MAP.md + DIFF-REPORT.md
  read (~/workspace/_cut108-fill-20261114/). Beats A+B gated + pushed:
  dreamgirl_ep01_cut108_ab_v1.mp4, commit a6da6fa, 192 drawings, 384f, 16.000s,
  12.00/sec, tier V3. Beat C 0/48 — batch 8 (G25–G28) failed on output write
  (quota wall flicker) and the runtime BARRED re-issuing THOSE requests.
- This lane is COORDINATOR-AUTHORIZED as a FRESH generation task: new prompts,
  new requests, NOT a re-issue of the barred batch-8 requests.
- A+B assembly: build108.py (MAP A144+B48), crop108.py (pitch-search gutter
  detection), cells 400x400 PNG in grids/cells/<grid>/cNN.png. Full-cut
  assembly reuses that route: 240 drawings, 480f, 20.000s, 24fps, 1920x1080.

## THE BEAT (coordinator ruling: P-028 on TWOS, 48 drawings — NOT threes)
- P-028: EXTREME CLOSE-UP of the crayon Tammy: big round eyes, blue hair, tiny
  cross under one eye (kid remembered the cross — anchor survives even a child's
  drawing). Crayon lines wobbly and true. Camera ECU, locked. Timing f385–480
  (last 4s). Grin-fade payoff + Montray's "… everybody?" (VOX-MONTRAY, f385–480).
- FAMILY LOCK: blue-hoodie family throughout (match Beats A+B — blue crayon,
  same kid's hand). Do NOT mix in banked brown/grey families.
- DRIFT TO AVOID (from A+B gate): crayon hair colour flips blue/pink/black
  (hold BLUE); cap reads "CHAMPION" (hold CHAMPIONS — N/A in ECU, no cap in
  shot); late-cell "hair" must not read as a blue sunburst halo — hair is a
  blue crayon mass framing the face, wobbly scribble, NOT radiating spikes.
- ECU reference (grounded by eye): G20/c12 + G12/c12 — completed crayon face:
  round face, blue scribble hair, tiny cross under one eye, pink cheeks, bead
  necklace, smiling mouth, warm brown skin held in crayon. ECU = that face
  filling the frame, sketchbook paper edge to edge, nothing else in shot.
  Shimmer = crayon texture / paper grain / line wobble changes per cell.

## RULES (binding, unchanged)
- NO STILLS WITH PANS AND ZOOMS — real drawings and real motion only.
- SHOW-HIM-EVERYTHING: rejected/unused cells RETAINED and listed in DIFF-REPORT.
- APPROVED METHOD 3 available alongside GENERATED (CUT 101 v4) and DRAWN (G1/G2)
  — bar is accuracy + likeness. No interpolation, no AI inbetweeners, no Blender
  renders, no PIL composite frames, no square crops, no puppet rigs.
- 12 drawings/sec minimum, MEASURED, never guessed.
- FREE ROUTES ONLY: Horde first ("r2": false, "nsfw": true) — NOTE Horde 403s on
  >854px / kudos upfront and times out on long queues; built-in generation is
  the working fallback. Gemini 403 DO NOT USE. Leonardo only if free credits
  check out. Kaggle per route-switching law.
- ENVIRONMENT: disk quota wall flickers (Errno 122 — retry until grep-verified;
  use shell builtins when python writes fail; if /home/hatch writes block,
  compute in /tmp and move results in after the wall clears; never stage durable
  work in /tmp). If a generation request fails on output write, do NOT repeat
  that exact request — use a fresh request with output_dir = workdir root.

## PIPELINE / PROGRESS
- [x] Step 0: CHECKPOINT.md created; A+B lane docs read; workdir created after
  quota wall blocked mkdir for ~2.5 min (cleared try 10, 2026-11-15 ~00:55 CT).
  Disk 122G/150G (82%).
- [x] Step 1a: G33 GENERATED + EYE-GATED — 8/12 usable as a family (c05–c12:
  brown-fill face, loopy blue hair mass, cross, pink cheeks, necklace).
  c01–c03 FAIL white face + spiky sunburst hair; c04 FAIL blue cheeks + white
  face + spiky hair. FAMILY DECISION: Beat C must match the A+B drawing as
  last seen (G30/c12, f383–384: PALE face, blue hair, cross, pink cheeks,
  necklace) — a brown fill at the CUT TO would be a continuity break, not
  shimmer. G33 browns banked as spares. G34–G36 prompt pins PALE face like
  the reference + loopy hair mass, no straight spikes.
- [x] Step 1b: G34 GENERATED + EYE-GATED — 0/12. Pale face held in all 12,
  cross + pink cheeks + necklace present, BUT hands holding crayons bleed into
  EVERY cell (bottom corners + dark shape top-left) — the fingertip in ref
  v1 was the bleed vector. Also the 12 panels are near-identical (shimmer too
  weak — boundary diffs would be near-zero). Retained as spares, none slotted.
  FIX: ref-ecu-face2.png re-cropped finger-free (115,85,285,245 — verified by
  eye, no hands); G35 prompt strengthens no-hands + asks for visible per-panel
  variation (stroke shift, cheek blush, smile curve vary slightly).
- [x] Step 1c: G35 GENERATED + EYE-GATED — 12/12 pale, NO hands (clean ref
  worked), BUT framing splits: cols 1–3 (c01–03, c05–07, c09–11) over-framed
  — face fills the whole panel, bead necklace cut off at the panel edges
  (beads peek at corners only); col 4 (c04, c08, c12) correctly framed — face
  ~3/4 of panel, FULL necklace visible, loopy hair. Cause: my G35 prompt said
  "fills the whole panel" — the generator obeyed it. FIX for G36+: "face fills
  about three-quarters of the panel, full bead necklace visible under the chin,
  margin of white paper around the whole drawing". G35 slotted: c04, c08, c12
  (3). Cols 1–3 = spares (necklace off-frame = incomplete drawing).
- [x] Step 1d: RE-CROP — uniform 360 was too tight for ECU cells (cut hair top
  + necklace); crop108.py now crops each grid to its OWN min-interior square
  (g33 381, g34 362, g35 396). Re-cropped 36 cells; eye-checked g33/c01 +
  g35/c04: face centered, full necklace, clean. G34 fingertips remain at
  bottom corners — G34 stays 0/12.
- Beat C bank: pale family slotted 3 (G35 c04/c08/c12); spares: G33 c05–c12
  (8, brown-fill family), G33 c01–c03 (pale but spiky hair), G34 0/12 (hands),
  G35 cols 1–3 (9, necklace off-frame).
- [x] Step 1e: G36 GENERATED + EYE-GATED — 9/12 strict PASS (c03, c04, c06, c07,
  c08, c09, c10, c11, c12: full necklace, pale face, cross, loopy blue hair,
  no hands; row 3 is the target family). FAIL: c01, c02 (necklace off-frame +
  spiky radiating hair = sunburst), c05 (necklace off-frame; hair loopy — spare).
  Crop-level spot-checks c01/c05/c09/c12 confirm the crop preserves necklaces.
  Pink inner ears in rows 1–2 = PASS-WITH-NOTE (tiny, disclosed).
- [!] INCIDENT: g35/c05.png was TRUNCATED (0 bytes) — the quota-wall crop run
  rewrote g35 mid-flicker and my skip logic then trusted the file count.
  Found by PIL load check of all 48 cells; deleted + re-cropped g35, verified
  OK (396²). LESSON: verify every cell loads after any wall-hit run; file
  count alone is not proof. All 48 Beat C cells now load clean.
- Beat C strict bank: G35 3 + G36 9 = 12. Need 36 more.
- [x] Step 1f: G37 GENERATED + EYE-GATED — 12/12 PASS (all pale, full necklace,
  loopy hair, cross, pink cheeks, no hands). Bead colours mixed pink/purple/
  blue vs blue in G35/G36 = PASS-WITH-NOTE (disclosed; order beat by grid so
  bead colour changes at grid boundaries, not cell to cell).
- [!] CROP FIX: G37's gutter detection bloated (rowbands 77px/94px — white
  paper between drawing and true gutter read as one bright run); first crop
  (349²) cut the necklaces off. crop108.py now has a UNIFORM_PITCH override
  for G37 (exact 480x427 panels, 4px trim → 410² cells). Re-cropped; eye-
  checked c01/c09/c12: full necklaces, clean. G33/G35/G36 detections verified
  good (spot-checked crops match grid view); only G37 needed the override.
- Beat C strict bank: G35 3 + G36 9 + G37 12 = 24. Need 24 more.
- [x] Step 1g: G38 GENERATED + EYE-GATED — 12/12 PASS (all pale, full necklace,
  cross, pink cheeks, loopy hair, no hands; beads blue/pink like G37). c12
  PASS-WITH-NOTE (right-side hair strands straighter than the family norm,
  hanging down, not radiating — disclosed). Crop: detection bloated again
  (92px colbands) → G38 added to UNIFORM_PITCH override, re-cropped 410²,
  verified c01/c12.
- Beat C strict bank: G35 3 + G36 9 + G37 12 + G38 12 = 36. Need 12 more.
- [x] Step 1h: G39 GENERATED + EYE-GATED — 9/12 PASS (c03–c11: full necklace,
  pale face, cross, pink cheeks, loopy hair, no hands). FAIL: c01, c02 (spiky
  radiating hair = sunburst), c12 (dense straight strokes radiating outward —
  reads as spiky halo, not loopy scribble; held to the same bar as G36 c01/c02).
  Bead colours vary more in G39 (yellow/blue c05, green/teal c06, tan c09/c11)
  = PASS-WITH-NOTE (kid's crayon variation, disclosed). Crop: detection OK
  (393²), spot-checked c03/c12.
- Beat C strict bank: G35 3 + G36 9 + G37 12 + G38 12 + G39 9 = 45. Need 3 more.
- [x] Step 1i: G40 GENERATED + EYE-GATED — 3/12 slotted (c03, c07, c11: full
  necklace, pale face, cross, pink cheeks, dense crosshatch hair reading as a
  scribbled mass at crop level). c01, c02 FAIL (spiky radiating hair). c04,
  c05, c06, c08, c09, c10, c12 = in-family spares (grid-level gated, not
  crop-verified, not needed — 48 reached). Crop: detection OK (380²).
- [x] Step 1 COMPLETE — BEAT C CLOSED at 48 strict cells:
  G35 c04,c08,c12 (3) + G36 c03,c04,c06,c07,c08,c09,c10,c11,c12 (9) +
  G37 c01–c12 (12) + G38 c01–c12 (12) + G39 c03–c11 (9) + G40 c03,c07,c11 (3)
  = 48. Order: grouped by grid (bead-colour/framing changes at grid
  boundaries, never cell to cell). All 96 Beat C cells verified loading.
- [ ] Step 2: Crop done (all 8 grids, 96 cells). Beat C cells 349–410²
  (per-grid min-interior squares); A+B cells are 400² in the fill lane.
- [x] Step 3: FULL CUT ASSEMBLED + VERIFIED — dreamgirl_ep01_cut108_v1.mp4:
  29,026,462 bytes, SHA-256
  48c0af2057bf513757708b774582925b620b1f63c59a3f0c560a1eee7efae2ed.
  ffprobe: h264, 1920x1080, 24/1 fps, duration 20.000000s,
  nb_read_frames=480. 240 unique drawings, twos, 12.00 drawings/sec MEASURED
  (240/20.0). Frame-diff on rendered stills: intra max 0.0000% (perfect twos
  holds); boundary min 19.83%, mean 46.94%, p5 24.10%; 0/239 below the 2% bar.
  Beat C boundaries alone: min 21.56%, mean 44.24%, max 67.77% (n=47) — the
  ECU shimmer is real, measured motion, not near-identical holds. B→C CUT TO
  (f384→385) = 86.98%; A→B cut (f288→289) = 84.4%. Own-eyes spot frames f0001
  (A open: Montray grins, first crayon circle, CHAMPIONS cap), f0289 (B open:
  leans in, cap shadows eyes, kids draw crayon face w/ cross), f0385 (C open:
  ECU crayon Tammy, cross, pink cheeks, blue loopy hair, necklace), f0480
  (C end) — all clean, no gutter strips, no seams.
- [!] BUILD INCIDENTS: (1) /tmp is a 512M tmpfs, 69% full at build start —
  first run died ENOSPC at frame ~399/480. Freed /tmp by deleting the A+B
  lane's STALE intermediates (/tmp/cut108_ab_frames 114M + /tmp ab mp4 copy
  23M — deliverable is staged on the branch; frames reproducible) and my
  partial frames; left the CUT 109 lane's /tmp/_cut109-fill-20261115 (235M)
  untouched. (2) Second run rendered all 480 frames but ffmpeg's +faststart
  second pass died ENOSPC on /tmp (moov rewrite needs ~2x mp4); re-encoded
  straight to the WORKSPACE mp4 (frames stayed in /tmp) — OK try 1.
  LESSON: /tmp tmpfs is 512M — a 480f build needs frames + mp4 + faststart
  headroom (~200M); encode the mp4 to the workspace, not /tmp.
- [ ] Step 4: Gate docs (GATE-REPORT full, DIFF-REPORT full G01–G40,
  FRAME-MAP 240 rows, SHA256SUMS) + stage dreamgirl_ep01_cut108_v1.mp4 in
  cut dir (KEEP ab_v1 partial — do not delete it). Commit + push, NO MERGE.
- [ ] Step 5: Report to coordinator with drawings/sec MEASURED from assembled
  full file, plus disclosures. Or stuck with the exact blocker.

## GRID PLAN (Beat C, f385–480, twos, 48 drawings)
- G33: ECU crayon Tammy, base framing — face fills frame, paper edge to edge
  (12 cells, shimmer variation 1: line wobble + grain shift).
- G34: ECU, same framing — shimmer variation 2 (crayon texture shifts, cross
  + necklace + pink cheeks held).
- G35: ECU, same framing — shimmer variation 3 (slight head tilt / smile
  warmth variation per cell, still locked ECU).
- G36: ECU, same framing — shimmer variation 4 (final 12 cells, payoff hold).
- Prompt discipline (A+B lessons): never "two big eyes" (bleed vector) — say
  "smiling crayon face"; blue = crayon marks on paper only; hair = BLUE crayon
  mass framing the face, never radiating spikes/sunburst; cross tiny under ONE
  eye; warm brown skin held in crayon; wobbly true crayon lines; paper grain.

## GENERATION RECEIPTS (built-in generation snapshot_ids, for traceability)
- G33: 1010f106-7104-418f-acee-2c3fb8a4490a:k21905 (8/12 usable, brown family)
- G34: 0b5f2073-23e2-4b61-a994-abd9960052aa:hi7pms (0/12, hands)
- G35: 52c670dd-f907-4931-bbb3-be6304696bc1:04xwua (3/12 slotted)
- G36: 8d2904d1-6aa3-475c-bd7f-88be9bee1779:g18io2 (9/12 slotted)
- G37: d6e92a86-5051-4535-8210-d182e2c6528b:ib3g3o (12/12)
- G38: 5c74db99-91b4-4460-842f-c7605f571a6f:vftgqm (12/12)
- G39: 1e10e4d2-85f7-49de-bcda-616c2ccb9b01:urc97d (9/12 slotted)
- G40: 99d61378-8566-4cc0-8d37-869a3a5863d1:0i6jrw (3/12 slotted)

## GAPS / OPEN ITEMS (inherited, unchanged)
- G1: PREPRODUCTION-PIPELINE.md does NOT exist in dream-girl repo.
- G2: Montray body+outfit sheet v1 owner verdict PENDING.
- G3: VOX-MONTRAY voice ref TBD; kid line CAPTION ONLY. VOX + SFX MISSING_CLIP.
- G4: Konte f-number overlap + threes deviation — coordinator ruled TWOS for C.
- G5: No CUE-SHEET audio cue IDs for CUT 108 yet.
- G6: Kids' designs: no locked refs (CUT 102 precedent). ECU has no kids in shot.
