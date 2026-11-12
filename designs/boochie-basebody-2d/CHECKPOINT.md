# BOOCHIE 2D BARE-BODY + CLOTHING-PIECES — CHECKPOINT
Lane: BOOCHIE 2D BARE-BODY (Dream Girl) | Started 2026-11-12 ~15:25 CT | LANDED to branch 2026-11-12 (see STAGING)
Workdir: ~/workspace/_cast-basebodies-20261112/boochie-2d/
Staging branch: basebody/boochie-2d (NO merge — owner judges first)
Owner order: 2026-11-12 15:13 CT — characters change clothes (relaxed wear at home, less clothes, shirtless outside, swimwear at beach); build BARE-BODY base + clothing as SEPARATE pieces + outfit sheets as before.

## STATUS — FINAL
- [x] Workdir created, CHECKPOINT.md created (this file)
- [x] Harmony method read (docs/production/HARMONY-CUTOUT-METHOD.md from origin/method/harmony-cutout, 162 lines; identical to local copy)
- [x] Step 0 — verified existing refs/sheets on disk (sizes/hashes/dims) + own-eyes inspect
- [x] Step 1 — bare-body T-pose sheet ATTEMPTED, BLOCKED (see BLOCKER 1) — NOT re-attempted
- [x] PIL reassembly of v3 puppet from manifest offsets (tools/reassemble_v3.py): FRONT + BACK PASS, TQ FAILS (see FINDINGS)
- [x] Step 3 — clothing as separate pieces: everyday set (17, from v3) + relaxed (5) + swim (2) = 24 pieces, all RGBA real alpha
- [x] Step 7 — outfit sheets: everyday (composite) + relaxed/home + swimwear (generated, own-eyes gated)
- [x] PIECE-MANIFEST.json written (current + everyday + UNUSED + assembly + impurities + owed)
- [x] Step 8 — STAGED to branch basebody/boochie-2d, pushed, verified (see STAGING)
- [ ] Step 2 — bare-body Harmony pieces: OWED on the bare base (blocked with Step 1)
- [ ] Step 4 — Grease Pencil overlay FIRST: BLOCKED — no Blender on this VM; deferred to a Blender lane
- [ ] Step 5 — pegs/hierarchy/pivots: partial (draw order recorded; pegs need Blender)
- [ ] Step 6 — assembly check: FRONT + BACK PASS; TQ FAIL/UNRESOLVED

## HARD RULES (binding)
- ONE THING PER PIECE — clothing NEVER baked into base body. Censoring is a POST layer, never baked in.
- NEVER use the model as its own reference — approved portraits + sheets only.
- LIKENESS LOCK: mohawk + tight compact dreads (defined curl clumps close to head, ears visible); NEVER loose afro. Clear-frame glasses, cross earrings, dragon jacket, katana. Comedic-relief villain / secret anti-hero.
- Skin-tone lock: never lighten him.
- Gate every piece own-eyes vs approved refs before reporting done. Deliverables with images under FRESH filenames, never text-only claims.
- NO Blender renders until a memory window opens (check free memory; one Blender at a time, solo). Blender NOT INSTALLED on this VM at all (see BLOCKER 3).
- NO video clips (stop order covers videos; pieces/sheets continue).
- Generation refusals: one real attempt max per route, record exact error, then move to next route. Do NOT reword/retry/bypass a refusal.

## VERIFIED SOURCES (from disk, 2026-11-12)
- designs/cutout-boochie-v2.png — 690x740 RGBA, sha256 8bed9edc27e86e45e... (own-eyes: B&W manga upper-body, tall curly mass, glasses, dragon jacket, chains, cross pendant)
- designs/cutout-boochie.png — 1280x1903 RGBA, sha256 c2f585a678d2ad518... (samurai-flash TQ source)
- designs/media-generation-boochie-character-sheet-v1-*.webp — 1920x1280, 673,900 B, sha256 800a1c4f61765d41... (own-eyes: main standing/scheme pose + samurai-flash + expression study + money-bag motif)
- designs/media-generation-boochie-body-outfit-sheet-v1-*.webp — 1920x1280, 649,326 B, sha256 3e644b510af27bf5... (own-eyes: front/back/side full-body, scheming pose, detail panels. Body: LIGHT-BROWN SKIN, SLIM/TALL/LEAN, MOHAWK W/ SHAVED SIDES, mustache + chin scruff, cross hoop + stud earrings. "HEIGHT 6'1" is generator-invented, NOT canon — never reproduce.)
- cast-refs/boochie-boo-1.jpg — real photo (dream-girl/cast-refs/; also mguide/docs/cast-refs/). Only photo on his profile: couch shot, black hoodie, pink pants, drumsticks, glasses, spiky hair.
- episodes/ep01/boochie-puppet/pieces/ — v3 puppet (merge 7d5c0509): FRONT 40, BACK 20, TQ 40, KATANA 1 = 112 total. CLOTHED — placement reference ONLY, not the bare base. All 112 RGBA with real alpha (PIL verified, 0 problems).
- episodes/ep01/boochie-puppet/manifest.json — FRONT HAND_R not visible (hand in pocket); TQ jacket flare tip cut at frame edge; shoes low-top black sneakers. Blink cycle + 10-slot mouth map (4 distinct mouth drawings).
- Method tools: ~/workspace/_harmony-cutout-method-20261112/scripts/ (harmony_cutout_setup.py, harmony_cutout_audit.py) — NOT tools/harmony-cutout/ as briefed.
- Sibling lane pattern: ~/workspace/_cast-basebodies-20261112/janae-2d/. Janae lane hit the same built-in refusal 2026-11-11.

## BLOCKERS
1. BARE-BODY T-POSE SHEET — REFUSED by built-in generator (media.generate_image, 2026-11-12 ~15:40 CT): `typed server error: integrity_check_failed`. One attempt only, NOT re-attempted, NOT reworded, NOT routed through another endpoint (per instruction: do not repeat the refused request through another tool/endpoint). TRUE BARE TURNAROUND (front/3-4/side/back) is OWED — only via a genuinely open route (owner's own Argon/Gemini run, or a future unblocked route). Bare-body pieces + shirtless look are owed with it. Nothing bare is faked or assembled from clothed art.
2. TQ FEATURE PLACEMENT UNRESOLVED — see FINDINGS. Needs Blender + the .blend to resolve; not presented as gated.
3. NO BLENDER ON THIS VM — `which blender` empty; ~/workspace/tools/blender gone (tools/ archived 2026-10-31 to GitHub release tools-archive-2026-10-31, local copy deleted). harmony_cutout_audit.py (needs bpy) CANNOT run here. Grease Pencil overlay + pegs + pivots + audit all deferred to a Blender lane (restore tools archive first). PIL reassembly + own-eyes is the gate used instead.

## FINDINGS — PIL REASSEMBLY (tools/reassemble_v3.py, manifest offsets, STD eyes + REST mouth)
- 112 pieces: sizes all match manifest; sha256 truncated hashes in manifest do NOT reproduce from files on disk (all 112 differ; e.g. FRONT_MOHAWK manifest 3e17a79bf2b4c36d vs computed 7125bfe33a7a22e7). Manifest hashes likely computed over different bytes (pre-re-encode) or a different hash input — recorded as a discrepancy, not treated as corruption: sizes + alpha + visual tiling all verify. Duplicate-content pieces share hashes in both (EYES_CLOSED == EYES_HAPPY, same drawing — matches manifest note).
- FRONT (465x865, 26 pieces): PASS. Coherent figure, matches v1 body sheet front view. Minor pre-existing artifact: mohawk piece has a hard vertical cut on its left edge.
- BACK (455x710, 20 pieces): PASS. Coherent, matches v1 back view. Minor pre-existing artifact: thin vertical stray line above the hair at top center.
- TQ (1280x1903, 27 pieces): FAIL. Feature pieces misplace vs the head base when pasted at manifest offsets — EYES_STD L/R land ON THE HAIR (skin-tone rectangles with eyes, floating on black curls), MOUTH_01 lands as a skin rectangle across the cheek/ear, BROW pieces land as a black band across the hair; all ~90-120px too high and ~60px too far right vs the source (verified against cutout-boochie.png head crop, /tmp/boochie_tq_head*.png). Torso/jacket/arms/legs/shoes tile correctly. White diagonal occlusion over the chin/jaw (unexplained — likely a pale-pink-background piece edge; not opaque-white per pixel scan). The v3 lane's own proof quick_TQ.png is small/washed-out and could not have caught this. TQ is NOT gated; resolve in Blender against DG_BOOCHIE_PUPPET.blend before any TQ use.
- Draw order used (back->front): BODYCOMP, LEG, SHOE, ARM, HAND, NECK, HEAD_BASE, EAR, EYES_STD, BROW, MOUTH_01, GLASSES, JACKET, CHAINS, MOHAWK.

## FINDINGS — CLOTHING CUTS (tools/cut_outfits.py; v1 legacy skin rule -> v2 k-means skin -> v3 width-drop hem trim -> v4 th-75 trunks trim)
- Current set = v3 (own-eyes gated): relaxed tee front/back, relaxed shorts front/back (clean hems), relaxed slides front (BOTH slides), swim trunks front/side.
- v4 trunks front is a BROKEN CUT (th-75 trim cut mid-pattern, 189x80, opaque 5,488 — the lower trunks pattern is mostly white clouds so strict-dark trim fails). v3 trunks stand. All other v4 files are byte-identical to v3.
- Known impurities (logged in PIECE-MANIFEST.json): tee/trunks pieces still carry forearms+hands at the sides — pale/highlight skin merges with white fabric in k-means because B&W manga skin is mostly uncolored paper + hatch; true separation needs a segmentation model (SAM) or the bare base. Tee front carries the chains+cross at the collar. Slides carry thin red ground-shadow streaks. Shorts front carries fingertip slivers at top corners. Sheets print "HEIGHT: 6'1"" (generator-invented, NOT canon). Swim sheet torso reads slightly more muscular than the v1 slim/lean build.

## ARTIFACTS (workdir)
- HARMONY-CUTOUT-METHOD.md — 162 lines (git show origin/method/harmony-cutout)
- tools/reassemble_v3.py — PIL reassembly + hash/size verification script
- tools/cut_outfits.py — outfit-sheet cutter (panel detect, k-means skin, trims; v1-v4 history in-file)
- assembly/boochie-v3-reassembled-front-v1.png — 465x865, 311,132 B, sha256 7a0d1a19b1cd3a01 (PASS)
- assembly/boochie-v3-reassembled-back-v1.png — 455x710, 223,602 B, sha256 efc49e3baf3f9805 (PASS)
- assembly/boochie-v3-reassembled-tq-v1.png — 1280x1903, 1,824,635 B, sha256 9a6059bfd60934d8 (FAIL — see FINDINGS)
- assembly/boochie-clothing-pieces-contact-v3.png — own-eyes gate for the 7 current cuts
- assembly/boochie-cut-debug-relaxed-v1.png / -swim-v1.png — panel/figure/band debug overlays
- sheets/boochie-outfit-everyday-v1.png — 1200x1080, everyday composite (FRONT + BACK reassemblies)
- sheets/media-generation-boochie-outfit-relaxed-home-v1-0-36d6eb97-34c5-48f7-90e3-cec3c163e81b.webp — 1920x1280, 361,090 B (generated, own-eyes PASS)
- sheets/media-generation-boochie-outfit-swimwear-v1-0-af6fea95-32a2-4291-9856-8be3760a3b48.webp — 1920x1280, 390,398 B (generated, own-eyes PASS)
- clothing/relaxed/*-v3.png (5) + clothing/swim/*-v3.png (2) — current cuts, all RGBA real alpha
- clothing/everyday/*-v1.png (17) + EVERYDAY-MANIFEST.json — v3 puppet clothing, staged verbatim
- clothing/CLOTHING-MANIFEST.json — per-run cut manifest (v4 run; see PIECE-MANIFEST.json for current-set record)
- PIECE-MANIFEST.json — consolidated manifest (current + everyday + UNUSED + assembly + impurities + owed)

## STAGING
- Branch: basebody/boochie-2d (NO merge — owner judges first). Commit 5fba7787002328e3acbe3257c60a00883bc62378 ("Boochie 2D bare-body + clothing pieces..."), pushed to origin 2026-11-12, read-back verified: 40 files on origin/basebody/boochie-2d, tee-front piece sha256 matches workdir byte-for-byte (e20ba91d73e3...).
- Staged via git worktree at ~/workspace/_cast-basebodies-20261112/boochie-2d-repo (shared repo checkout untouched — it sits on industry-pullin with uncommitted changes, not mine).
- Path in repo: designs/boochie-basebody-2d/ (mirrors quezada-2d pattern) + designs/boochie-outfit-*.png/webp at designs/ root.
- PR: https://github.com/mhvnsnt/dream-girl/pull/new/basebody/boochie-2d (not created — owner judges the branch first).


## OWED (for the parent / next lane)
- TRUE BARE TURNAROUND + bare-body pieces + shirtless look (BLOCKER 1).
- Everyday hoodie / cargo pants / crossbody pouch as SEPARATE pieces (v3 BODYCOMP bakes them into one composite).
- Grease Pencil overlay + pegs + pivots + audit (BLOCKER 3 — needs Blender restore).
- TQ view resolution (FINDING — needs Blender + .blend).
- True garment/body separation for tee/trunks (pale-skin merge; SAM or bare base).

## NEXT STEP
Report to parent coordinator. Owner judges the staged branch. No further work in this lane until the bare-base route opens or the owner judges.
