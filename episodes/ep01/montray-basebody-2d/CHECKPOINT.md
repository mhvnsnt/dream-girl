# MONTRAY 2D — BARE-BODY + CLOTHING-PIECES LANE — CHECKPOINT
Owner order: 2026-11-12 15:13 CT — characters change clothes (relaxed at home, less clothes, shirtless outside, swimwear at beach); build BARE-BODY base + clothing as SEPARATE pieces + outfit sheets. FLA-style cutout pieces, Harmony method.
Branch: basebody/montray-2d (stage only, NO merge — owner judges first). NO video clips.

## Status: IN PROGRESS — setup / verification
- Workdir created: ~/workspace/_cast-basebodies-20261112/montray-2d/
- Verified on disk 2026-11-12 21:23 CT:
  - Montray v01 puppet (PR #22): 85 files in ~/workspace/dream-girl/episodes/ep01/montray-puppet/pieces/ (84 PNGs + PIECE-MANIFEST.json) — CLOTHED, placement reference only, NOT the bare base.
  - Refs: ~/workspace/dream-girl/designs/cutout-montray.png (1,303,177 B) + Montray sheet v1 webp (683,970 B, media-generation-montray-character-sheet-v1-0-acb4ad4a-def5-42f1-a274-50e18bca7791.webp).
  - Memory: 7.7Gi total, 5.3Gi used, 186Mi free, 2.5Gi available — TIGHT. No Blender renders until a window opens; generation/cutting first.
  - Disk: 108G/150G used (73%), 42G avail.
  - NOTE: task's tools path ~/workspace/_harmony-cutout-method-20261112/tools/harmony-cutout/ does NOT exist. Actual dir ~/workspace/_harmony-cutout-method-20261112/ exists with CHECKPOINT.md, docs/, proof/, scripts/, templates/ — investigating actual layout.
- Dream Girl repo AGENTS.md read (BIBLE, CAST, MUSE-OPERATING-RULES, PREPRODUCTION-PIPELINE, AGENT-STUDIO; scene-builder skill noted).

## Artifacts so far
- CHECKPOINT.md (this file) — ~/workspace/_cast-basebodies-20261112/montray-2d/CHECKPOINT.md

## Next step (exact)
1. Inspect ~/workspace/_harmony-cutout-method-20261112/ actual layout (docs/production/HARMONY-CUTOUT-METHOD.md) + read Montray CAST.md entry + BIBLE skin-tone/body rules.
2. Read v01 PIECE-MANIFEST.json + view approved refs (cutout-montray.png, sheet v1) own-eyes.
3. Build bare-body T-pose sheet (front/3-4/side/back) via free image gen (local-free-image-gen skill), Grease Pencil overlay first, then cut pieces.
4. Build clothing pieces (everyday skate wear / relaxed-home / swimwear; shirtless = bare torso) + outfit sheets.
5. Assembly check (assembled puppet vs model sheet, front + 3/4, own-eyes zoomed), audit script, stage to branch basebody/montray-2d, report to parent.

## UPDATE 2026-11-12 ~21:35 CT — refs gated own-eyes, generation route confirmed
- Workdir subdirs created: sheets/ pieces/ clothing/ overlay/ proof/ (empty).
- Verified:
  - v01 puppet README: 74 rig pieces FR40/TQ23/BK11, .blend v01 236,028 B, 37 bones, 24 proofs. Residuals: TQ vertical white bar + pink streak (14,998 px / 11% of TQ figure uncovered), CTRL_GAZE dead control, POSES_LIBRARY akimbo reads wrong, neutral TQ stand OWED. Body+outfit sheet v1 UNVERDICTED (no owner approval claimed).
  - FRONT_BODYCOMP viewed own-eyes: white patched jumpsuit torso — clothed, NOT reusable as bare torso. Face/eyes/mouth/hair v01 pieces are the same face and ARE reusable in principle; bare torso/arms/legs/feet/hands must be NEW.
  - cutout-montray.png (895x1017 RGBA): B&W manga shirtless skate action — bare torso anatomy (muscular, defined pecs/abs, broad shoulders), long flying dreads, beard, gold chain, black baggy cargo pants. ACTION pose, not a base.
  - Sheet v1 webp (683,970 B): FULL design sheet — left shirtless action; right TEACHER LOOK T-pose (white patched jumpsuit + black Champions cap, arms out) = effectively the clean neutral pose for proportions/placement; head study (yellow headwrap, long dreads, beard, calm/teaching); skateboard detail (wave+star, 8.5"). Notes: "DARK SKIN, FULL BEARD & MUSTACHE, LONG DREADLOCKS; OUTFITS: ACTION — SHIRTLESS + BLACK CARGO PANTS; TEACHER — WHITE PATCHED JUMPSUIT + CAP; ACCESSORIES: TWO GOLD CHAINS, EARRING (NONE); CALM/ENCOURAGING/FOCUSED/MENTOR". Age/height BLANK on sheet.
  - cast-refs/montray-brooks-1.jpg (302,547 B): best close-up — deep warm brown skin (HOLD this depth, skin-tone lock), full dark beard + mustache, thick shoulder-length dreads (dark brown/black, lighter brown tips), brown QUICKIE MART TULSA–COSTA RICA cap, gold chains, broad nose, full lips.
  - cast-refs/montray-brooks-fullbody-1.jpg (180,316 B): white patched jumpsuit + white CHAMPIONS cap, long dreads to chest, arms raised teaching kids at Quickie Mart. Build: tall, lean-athletic, broad shoulders.
  - cast-refs/ lives at ~/workspace/dream-girl/cast-refs/ (NOT docs/cast-refs/): montray-brooks-1/2/3, fullbody-1/2/3, style-glasses, style-yellowwrap.
  - CAST.md MONTRAY §113-124: skateboarder, skate lessons at Quickie Mart #universityofskate, white patched jumpsuit + Champions cap.
  - BIBLE: Skin-Tone Lock (never lighten), Body Fidelity (draw the real build, never slim).
  - Memory: ~2.2Gi available, 369Mi free — TIGHT. No Blender renders until a window opens; generation/cutting first.
  - Repo: ~/workspace/dream-girl on branch industry-pullin (HEAD eebb4e6), pre-existing uncommitted changes (M production/agent-studio/SKILLS.md, ?? AGENTS.md, ?? skills/) — NOT mine, do not touch. Do NOT switch branch; staging branch basebody/montray-2d created at staging time.
  - Harmony tools path in brief does NOT exist. ACTUAL: ~/workspace/_harmony-cutout-method-20261112/{docs/HARMONY-CUTOUT-METHOD.md, scripts/harmony_cutout_setup.py, scripts/harmony_cutout_audit.py, templates/ASSEMBLY-CHECKLIST.md, templates/PIECE-MANIFEST.json}. Method doc READ IN FULL (10 steps; owner's overlay-fill method IS the placement step; clean T-pose base; one thing per piece; both sides of every paired feature; assembly check gate). Setup/audit scripts are Blender scripts — deferred until a memory window opens.
  - Parent coordinator CHECKPOINT read: Wave-1 lane 4 of 8; Valerie block is Valerie-only, does not block Montray; Tammy/Janae Route-1 bare gens refused integrity_check_failed 2026-11-11 — same refusal risk exists here, fallback = derive from approved shirtless art.
  - Sibling lanes quezada-2d + tammy-2d checked: checkpoint-only so far, no artifacts yet; tammy-2d subdirs empty.
  - Generation route: local-free-image-gen skill tooling GONE (trippedd-studio/tools/image-gen/ does not exist; ~/workspace/tools/ archived 2026-10-31). Route = media.generate_image (Muse pipeline, reference-driven, max 4 calls/response) with montray-brooks-1.jpg as identity ref + cutout + sheet v1 as style/anatomy refs.

## Next step (exact)
1. media.generate_image call 1: bare-body T-pose turnaround (front/3-4/side/back), refs = montray-brooks-1.jpg (identity) + cutout-montray.png (bare torso anatomy/style) + sheet v1 webp (T-pose proportions), output to sheets/ as montray-barebody-turnaround-v1. Gate own-eyes vs refs (face, dreads, beard, skin depth, build). If refused (integrity), record the exact refusal and pivot to derivation from approved shirtless art — do NOT reword/retry to bypass.
2. Cut bare-body Harmony pieces from the gated turnaround (PIL, real-alpha verify) + reuse v01 head-feature pieces where identical.
3. Clothing pieces (everyday jumpsuit set / relaxed-home / swimwear; shirtless = bare torso) + outfit sheets.
4. Grease Pencil overlay first in Blender when a memory window opens (setup script), pegs/hierarchy/pivots/draw order, audit script, ASSEMBLY CHECK (assembled puppet vs model sheet, front + 3/4, own-eyes zoomed).
5. Stage to branch basebody/montray-2d, NO merge. Report to parent coordinator.

## UPDATE 2026-11-12 ~21:40 CT — TRUE BARE TURNAROUND GENERATION REFUSED (recorded, do NOT retry)
- media.generate_image call 1 (bare-body T-pose turnaround, front/3-4/side/back, refs montray-brooks-1.jpg + cutout-montray.png + sheet v1): REFUSED — typed server error, kind integrity_check_failed. Message: "You were unable to create the requested image because it would violate a safety policy or content policy."
- Per developer direction: do NOT repeat this request, including with changed arguments or through another tool or endpoint. Do NOT bypass. This is the SAME refusal Tammy/Janae hit 2026-11-11 (integrity_check_failed) per coordinator checkpoint.
- CONSEQUENCE (honest): no true bare T-pose turnaround (all 4 views, anatomically complete) can be built in this lane right now — generation refused, and no approved bare art exists for back view, side view, legs, feet, or lower body. That item stays BLOCKED, same as Tammy/Janae, awaiting a route that opens. It is NOT worked around by rewording.
- PIVOT (what IS buildable from real sources, no generation of bare imagery):
  1. SHIRTLESS-LOOK pieces cut from APPROVED shirtless art (cutout-montray.png / sheet v1 action panel): bare torso + bare arms + hands, action-pose 3/4 view — the ACTION outfit (shirtless + black cargo pants) per sheet notes. Labeled action-pose-derived, NOT a T-pose base.
  2. HEAD/FACE feature pieces: reuse v01 FRONT face/eyes/mouth/hair pieces (same face) — catalogued with hashes.
  3. CLOTHING as separate pieces: everyday jumpsuit set = v01 pieces re-catalogued (they already exist as pieces); relaxed/home + swimwear outfit sheets via media.generate_image as INDEPENDENT CLOTHED requests (allowed — developer: may still use media.generate_image for independent requests).
  4. Outfit sheets: everyday (sheet v1 teacher panel, exists), shirtless-action (cutout, exists), relaxed (gen), swimwear (gen).
  5. Overlay: computed outline overlay of the v01 FRONT figure (PIL edge trace) as placement basis + piece manifest (Harmony template) + assembly check of shirtless pieces vs action art, own-eyes.
  6. Stage to branch basebody/montray-2d, NO merge. Report to parent with the blocked-item gap stated plainly.

## Next step (exact)
1. Python analysis of cutout-montray.png: size, background pink sample, figure mask (non-pink), anatomical bboxes for torso / arms / hands / cargo pants.
2. PIL cut of bare torso + bare arms + hands + cargo-pants pieces with real alpha (pink-bg removal by color distance), own-eyes gate each piece vs the approved art.
3. Copy + catalogue v01 everyday clothing pieces (jumpsuit bodycomp/arms/legs, cap, chains, shoes) into clothing/everyday/ with manifest entries.
4. media.generate_image call 2 (relaxed/home outfit sheet, CLOTHED) + call 3 (swimwear sheet, CLOTHED, swim trunks) — independent requests; if either refuses, record exactly and move on.
5. Overlay + PIECE-MANIFEST.json + assembly-check proof composite; stage to branch basebody/montray-2d; report to parent.

## UPDATE 2026-11-12 ~22:20 CT — PIECES GATED, SHEETS GATED, ASSEMBLY CHECK (body) PASSED
### Generation results (media.generate_image, 3 calls total)
- Call 1 bare-body T-pose turnaround: REFUSED integrity_check_failed (~21:40 CT) — BLOCKED, do not retry/bypass. Recorded in PIECE-MANIFEST.json `blocked`.
- Call 2 relaxed/home outfit sheet: OK — sheets/media-generation-montray-outfit-relaxed-v1-0-0e749159-b520-4a7d-8b54-5c7e351d7afc.webp (232,446 B). GATE own-eyes: PASS. Full-body front, white bg, B&W manga style. Yellow headwrap, white tee, grey shorts, white socks. Face reads as Montray (beard, dreads, brow), deep grey skin held. Left hand in pocket, right hand visible. Headwrap reads light (B&W style; canon yellow).
- Call 3 swimwear sheet: OK — sheets/media-generation-montray-outfit-swimwear-v1-0-bad44673-25ac-40bf-a54d-ff99ca049d32.webp (472,332 B). GATE own-eyes: PASS with notes. Full-body front on beach, ocean + sand, skateboard under R arm, dark drawstring swim trunks with cargo pocket, bare torso (defined abs/pecs matching approved action art), bare feet with correct toes. NOTES (owner judges): THREE layered gold chains (canon says TWO); watch/bracelet on L wrist (not in canon accessories). Face reads as Montray, deep grey skin held.

### Bare-action pieces (cut from approved shirtless art, cut_bare_action.py)
- v1 cut: 11 pieces. Gate found: TORSO caught chin/face; ARM_U_L caught beard sliver; ARM_F pieces CONTAINED the hands (overlap); HAND_R/L cut fingers off; SHOE_L cut shoe body off; PANTS caught bowl ledge/shoe. Pink-alpha verified CORRECT by pixel sample (pink px alpha=0; pink seen in single-piece views is the viewer compositing, not the file).
- v2.1 (current): TORSO (280,275)-(585,485); ARM_U_R (150,260)-(330,405); ARM_F_R (15,345)-(230,455); HAND_R (55,445)-(165,545); ARM_U_L (560,240)-(730,385); ARM_F_L (690,280)-(895,375); HAND_L (740,335)-(895,450); PANTS_L (215,460)-(455,855); PANTS_R (445,460)-(705,745); SHOE_L (250,845)-(450,1000); SHOE_R (550,700)-(700,825). All RGBA, binary alpha 0/255. Hashes/sizes in pieces/CUT-REPORT-v2.json. v1 kept (CUT-REPORT-v1.json), marked SUPERSEDED, not deleted.
- v2 gate fixes: ARM_F_L re-crop (frac 0.227→0.37); PANTS_R y1 800→745 (shoe excluded); L ankle gap found in reassembly (pants ended y830, shoe started y880) — fixed by measuring the source ankle region: cuff ends ~y850, shoe collar starts ~y845 → PANTS_L y1→855, SHOE_L y0→845.
- Seam checks (numeric, in PIECE-MANIFEST.json `seam_checks`): wrist R 683/683, wrist L 2741/2741, ankle R 6220/6220, ankle L 2000/2000 (both-opaque == union-opaque in every overlap = continuous ink, no gaps).
- ASSEMBLY CHECK (body portion): PASS — proof/bare-action-reassembly-v1.png viewed own-eyes: pieces tile back into the source figure, L ankle gap closed, torso/arms/hands/pants/shoes all align. Head absent by design (v01 HEADCOMP supplies it). Known notes: gold chains drawn on the torso piece (same precedent as v01 BODYCOMP; separate CHAINS piece also catalogued); shoe pieces carry board/bowl context (shoes sit on the board, not on pink); thin dread strands cross ARM_U pieces (hair crossing, noted); PANTS_L bottom-left carries a small bowl-ledge fragment; TORSO top carries a beard-bottom sliver (neck join).

### Everyday clothing (copied from v01 PR #22, hashes verified identical)
- clothing/everyday/: 14 files — BODYCOMP (234x312, sha c0476a59de41e980), ARM_U_L/R, ARM_F_L/R, LEG_THIGH_L/R, LEG_SHIN_L/R (shin includes shoe), CHAINS (94x99, sha 406dfc3caaeb9ced), DETAIL_CAP, DETAIL_SHOE, PROP_SKATEBOARD, PROP_SKATEBOARD_PINK. All RGBA. Source of record remains v01.
- Head features REUSED from v01 (catalogued in PIECE-MANIFEST.json, 36 entries): HEADCOMP (cap+dreads+beard, features erased = clean head base; NOTE cap baked in — inherited v01 design, flagged; cap-less head assembles from HAIR pieces + NECK_COVER + FACE), HAIR_BACK + HAIR_SIDE_L/R, NECK_COVER, EYES 12 (open/half/closed/happy × L/R), MOUTHS 13 (Blair frames 01–13).

### Overlay
- overlay/montray-front-overlay-v1.png (290x750 RGBA, 53,732 edge px): computed edge outline of the v01 FRONT_FIGURE (neutral-pose everyday figure) + center cross + frame border + safe area. Viewed own-eyes: clean red outline, all features traced. NOTE: top-left carries a "SE" text fragment from the adjacent sheet edge in the source crop; face interior detail lines included (outline trace, not silhouette). Placement basis for the FRONT view.

### Outfit sheets (4)
- Everyday/teacher: EXISTS (sheet v1 teacher T-pose, jumpsuit + Champions cap). Shirtless/action: EXISTS (cutout-montray.png). Relaxed/home: NEW v1 (gated PASS). Swimwear/beach: NEW v1 (gated PASS with notes).

### Still OWED (not claimed done)
- TRUE bare T-pose turnaround (front/3-4/side/back, anatomically complete): BLOCKED on generation refusal — see manifest `blocked`. Awaits a route that opens.
- Blender work (memory ~2.2Gi avail): scaffold via harmony_cutout_setup.py, Grease Pencil overlay traced in-Blender, pegs/hierarchy, pivots, draw order, audit script run, FULL assembly check (assembled puppet vs model sheet, front + 3/4). The 2D overlay above is the placement basis until then.

## Artifacts (final inventory)
- CHECKPOINT.md, cut_bare_action.py, finalize.py, PIECE-MANIFEST.json
- pieces/: 11 bare-action PNGs (v2.1) + CUT-REPORT-v2.json + CUT-REPORT-v1.json
- clothing/everyday/: 14 v01 pieces (hash-verified copies)
- sheets/: relaxed v1 webp (232,446 B) + swimwear v1 webp (472,332 B)
- overlay/: montray-front-overlay-v1.png (290x750)
- proof/: bare-action-pieces-contact-v2.png, bare-action-reassembly-v1.png, bare-action-reassembly-transparent-v1.png

## Next step (exact)
1. Stage to branch basebody/montray-2d (copy workdir into repo episodes/ep01/montray-basebody-2d/, commit ONLY that dir, push, switch working tree back to industry-pullin, verify). NO merge.
2. Report to parent coordinator with the blocked-item gap stated plainly.
