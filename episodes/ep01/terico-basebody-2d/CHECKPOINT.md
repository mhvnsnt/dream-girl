# TERICO 2D BARE-BODY + CLOTHING-PIECES — CHECKPOINT
Lane: TERICO 2D BARE-BODY (Dream Girl) | Started 2026-11-12 ~15:25 CT
Workdir: ~/workspace/_cast-basebodies-20261112/terico-2d/
Staging branch: basebody/terico-2d (NO merge — owner judges first)
Owner order: 2026-11-12 15:13 CT — characters change clothes (relaxed wear at home, less clothes, shirtless outside, swimwear at beach); build BARE-BODY base + clothing as SEPARATE pieces + outfit sheets as before.

## STATUS
- [x] Workdir created, CHECKPOINT.md created (this file)
- [x] Harmony method read (~/workspace/_harmony-cutout-method-20261112/docs/HARMONY-CUTOUT-METHOD.md, 162 lines — branch method/harmony-cutout does NOT exist in dream-girl repo; local copy used)
- [x] dream-girl/AGENTS.md read (BIBLE/CAST/MUSE-OPERATING-RULES/PREPRODUCTION-PIPELINE/AGENT-STUDIO; scene-builder skill noted — not a scene lane, no scene build)
- [x] Step 0 — verify existing refs/sheets on disk (sizes/hashes/dims) + own-eyes inspect (cutout-terico.png v9 + terico-v3.webp LOCKED + v1 body-outfit sheet + v1 puppet README/manifest)
- [x] Step 1 — bare-body T-pose sheet: ATTEMPTED routes 1–3, ALL REFUSED/GONE (see GENERATION ATTEMPTS). TRUE BARE TURNAROUND OWED/BLOCKED — owner-supplied base art or another approved route needed.
- [x] Step 2 — bare-body Harmony pieces: BARE-HEAD SET verified + re-manifested from v1 (FADE/BEARD/HEADCOMP/eyes x4/mouths x5/HAND_L/R, front+back+TQ, real alpha numbers in PIECE-MANIFEST.json). Bare torso/arms/legs/feet OWED (blocked with the turnaround).
- [x] Step 3 — clothing as separate pieces: v1 everyday set re-manifested (FLANNEL/TEE/JEANS/SNEAKERS/INGOT/VINYL) + NEW relaxed set (HOODIE/SWEATPANTS/SLIDES_L/R PASS; CAP UNUSED) + NEW swimwear set (BEACH_SHIRT/TRUNKS PASS as full-front overlays).
- [x] Step 4 — 2D overlay FIRST on clean front pose + placement (tools/build_assembly_overlay.py): overlay PNG + placement JSON with computed joints; Blender GP port OWED (memory).
- [x] Step 5 — pegs + hierarchy + pivots + draw order: 2D draw order + placement recorded; Blender pegs/hierarchy/pivots OWED (memory). Existing v1 blend already has 37-bone hierarchy for the clothed set.
- [x] Step 6 — assembly check: FRONT PASS — PIL composite vs FULLFIGURE: alpha overlap 0.9965, joint solid 724187 px, mean RGB diff 0.61 (independently reproduces v1 claim). Own-eyes gate: both eyes on anchors, mouth through beard window, no double features. 3/4 + Blender-render gates OWED.
- [x] Step 7 — outfit sheets: everyday v1 VERIFIED (existing) + relaxed v1 PASS + swimwear v1 PASS (both new, gated own-eyes).
- [ ] Step 8 — stage to branch basebody/terico-2d, report to parent coordinator

## HARD RULES (binding)
- ONE THING PER PIECE — clothing NEVER baked into base body. Censoring is a POST layer, never baked in.
- NEVER use the model as its own reference — approved portraits + sheets only.
- LIKENESS LOCK: NO drag — heavier build, full thick beard, short fade. His real look from his own photos; drag images on his page are meme pictures of other people, not him. Comedy creator, show Unfortunately Human.
- Body: heavier/fat male build — draw faithfully, never slimmed. Fan-service doctrine: every physique gets its moment.
- Skin-tone lock: never lighten him.
- Body-sheet "approx 5'9\" / ~220lb" is generator-invented, NOT canon — never reproduced.
- Gate every piece own-eyes vs approved refs before reporting done. Deliverables with images under FRESH filenames, never text-only claims.
- NO Blender renders until a memory window opens (check free memory; one Blender at a time, solo). Memory at start: 7.7G total, 5.3G used, 133M free, 2.5G available — NO Blender yet.
- NO video clips (stop order covers videos; pieces/sheets continue).
- Generation refusals: one real attempt max per route, record exact error, then move to next route. Do NOT reword/retry/bypass a refusal.

## VERIFIED SOURCES (from disk, 2026-11-12 — to be hash-verified in Step 0)
- episodes/ep01/terico-puppet/pieces/ — v1 puppet PR #46, blend v5 (DG_TERICO_PUPPET.blend, 157,824 B, md5 e18e30a8a92ef3628f4efbb8c4cf66b4): front 32 pieces, back 3, tq 5 (head only). CLOTHED (plaid flannel open over black tee, jeans, sneakers) — placement reference ONLY, not the bare base.
- episodes/ep01/terico-puppet/pieces_manifest.json — design_base: v3 LOCKED (designs/work/showcase-20261110/src/terico-v3.webp); front_base: designs/cutout-terico.png (v9 expansion of v3 main figure). cutout-terico-v2.png NOT used (different pose, hands clasped, tan/blue plaid + near-zero solid alpha haze). Face anchors (grid-measured 2026-11-11): front eyes (412,422)/(562,422), pair centre (487,422), span 150; mouth REST centre (510,532).
- designs/cutout-terico.png + cutout-terico-v2.png (384x1055 RGBA)
- designs/media-generation-terico-character-sheet-v2-*.webp — v2 character sheet
- designs/media-generation-terico-body-outfit-sheet-v1-*.webp — v1 body/outfit sheet
- cast-refs/terico-vega-*.jpg/png — real photos: terico-vega-1/2/3.jpg, terico-vega-fullbody-1/2.jpg, terico-vega-real-face.png, terico-vega-real-fist.png, terico-vega-real-fullbody-plaid.png, terico-vega-real-hoodie.png, terico-vega-real-partner-bed.png, terico-vega-real-partner-woods.png
- Method tools: ~/workspace/_harmony-cutout-method-20261112/scripts/ (harmony_cutout_setup.py, harmony_cutout_audit.py) — NOT tools/harmony-cutout/ as briefed.
- Sibling lane pattern: ~/workspace/_cast-basebodies-20261112/boochie-2d/ (CHECKPOINT + HARMONY-CUTOUT-METHOD.md), janae-2d/ (pieces/clothing/assembly/sheets/tools)

## ARTIFACTS
- sheets/media-generation-terico-outfit-relaxed-home-v1-0-f1e0e26a-0966-4103-91fa-16040f1d7c91.webp — 992x2480 RGB, 711828 B, md5 c3eadcd90b172042fe5c38cdbb1a7d12 — PASS own-eyes (grey hoodie + black cap + sweatpants + slides)
- sheets/media-generation-terico-outfit-swimwear-v1-0-5f1bea7d-d3ab-448c-a54b-71961a97828e.webp — 992x2480 RGB, 812082 B, md5 ae83dc67b8fa58073a824bf67aac559f — PASS own-eyes (open palm beach shirt + patterned trunks, bare feet)
- clothing/DG_TERICO_RELAXED_HOODIE.png — 978x1050 RGBA, 1777864 B, solid 0.814 — PASS (worn-shape v1)
- clothing/DG_TERICO_RELAXED_SWEATPANTS.png — 841x930 RGBA, 982741 B, solid 0.592 — PASS (worn-shape v1)
- clothing/DG_TERICO_RELAXED_SLIDES_L.png — 381x119 RGBA, 94818 B, solid 0.636 — PASS (shadow-hatch artifact noted)
- clothing/DG_TERICO_RELAXED_SLIDES_R.png — 367x200 RGBA, 129347 B, solid 0.472 — PASS (shadow-hatch artifact noted)
- clothing/DG_TERICO_SWIM_BEACH_SHIRT.png — 971x960 RGBA, 1729351 B, solid 0.797 — PASS as full-front overlay (painted chest window; v2 window-punch OWED)
- clothing/DG_TERICO_SWIM_TRUNKS.png — 874x430 RGBA, 717905 B, solid 0.811 — PASS as full-front overlay (shirt hem + hands ride; v2 clean OWED)
- clothing/DG_TERICO_RELAXED_CAP.png — 259x172 RGBA, 49226 B, solid 0.492 — UNUSED (brim fringe, no clean cut line; invented 'AEN' logo). File kept, marked in manifest.
- assembly/terico-front-assembly-composite-v1.png — 772x1701 RGBA, 1835881 B, md5 f3360e00827a5afd83bd00d220512047
- assembly/terico-front-overlay-v1.png — 772x1701, 1802605 B, md5 2d03c35b459a25dd6fa2932f6fb11d78 (overlay: border, center cross, 90% safe area, joints, piece boxes)
- assembly/terico-front-placement-v1.json — 3688 B (draw order, joints, piece boxes, diff numbers)
- assembly/terico-clothing-pieces-contact-v1.png — 1500x1680, 1848750 B (own-eyes gate sheet for the 7 cut pieces)
- assembly/terico-cap-recut-check-v1.png + terico-cap-recheck-v2/v3.png — cap cut attempts (evidence for UNUSED verdict)
- tools/build_assembly_overlay.py — assembly composite + diff + overlay + placement (re-runnable)
- tools/cut_clothing_pieces.py — depaper + band-cut script (re-runnable; note: importing it re-runs top-level cuts)
- PIECE-MANIFEST.json — 15160 B (full manifest: bare-head set, everyday set, new clothing, sheets, assembly, gaps)

## ALPHA AUDIT (v1 puppet pieces, PIL 2026-11-12 — all RGBA, real alpha)
- Front body pieces binary alpha (partial=0): BODYCOMP solid 0.842, ARM_UPPER_L 0.627, ARM_UPPER_R 0.639, ARM_FORE_L 0.695, ARM_FORE_R 0.825, THIGH_L 0.843, THIGH_R 0.571, SHIN_L 0.724, SHIN_R 0.545, FOOT_L 0.710, FOOT_R 0.668, FADE 0.729, BEARD 0.784, HEADCOMP 0.793, HAND_L 0.320, HAND_R 0.777.
- Eyes/mouths: anti-aliased partial alpha (EYES_OPEN solid 0.531 partial 1108px; MOUTH_REST 0.328 partial 888px; etc.).
- Outfit flats carry heavy partial alpha (soft cuts): FLANNEL solid 0.002 partial 77417; TEE 0.309 partial 20649; JEANS 0.008 partial 24211; SNEAKERS 0.001 partial 27389; INGOT 0.002 partial 27405; VINYL 0.001 partial 51219.
- Back/TQ pieces heavy partial alpha: BACK_BODYCOMP 0.256 partial 25673; BACK_HEADCOMP 0.023 partial 3236; BACK_LEGS 0.018 partial 23298; TQ_HEADCOMP 0.138 partial 58785; TQ_FADE 0.104 partial 38433; TQ_BEARD 0.203 partial 12084.

## OPEN GAPS (honest, not papered over)
1. TRUE BARE TURNAROUND + BARE-BODY PIECES: BLOCKED — routes 1–3 refused/gone. Needs owner-supplied base art or another approved route (owner-run Argon/Gemini).
2. Shirtless torso piece: OWED with the bare base.
3. BEACH_SHIRT window-punched v2 + clean TRUNKS v2 + clean CAP piece: OWED with the bare base.
4. Relaxed + swimwear 3/4 / side / back views: only fronts exist.
5. Blender GP overlay port + pegs/hierarchy/pivots + full assembly check (front + 3/4 renders): OWED when a memory window opens (one Blender at a time, solo).
6. CAST.md stale line: docs/CAST.md still carries old drag framing for Terico — superseded by the NO-drag lock; flagged, not edited by this lane.

## GENERATION ATTEMPTS (one real attempt max per route; refusals recorded, never reworded/retried/bypassed)
- Route 1 — built-in media.generate_image, bare-body T-pose turnaround sheet (refs: cast-refs/terico-vega-real-fullbody-plaid.png + designs/cutout-terico.png), 2026-11-12 ~15:35 CT: REFUSED — `integrity_check_failed` ("unable to create the requested image because it would violate a safety policy"). NOT re-attempted, NOT repeated through any other tool/endpoint. Same refusal family as Janae lane 2026-11-11 and Tammy lane.
- Route 2 — local-free-image-gen likeness_gen.py: TOOLING GONE — ~/workspace/trippedd-studio/ does not exist on disk (no likeness_gen.py, no gen.py). Not a refusal; the route has no tool. Recorded, moving on.
- Sibling precedent (quezada-2d CHECKPOINT, same wave): identical Route-1 refusal → PIVOT to the safer direction the refusal itself invites: base body as a standard animation base-body model sheet in NEUTRAL FITTED UNDERWEAR (briefs) — torso/arms/legs/hands/feet fully bare; shirtless = bare torso piece; all clothing swaps over it. Quezada lane has NOT yet landed an image from that pivot (sheets/ empty; gen/ holds JSON receipts only) — route unproven. HONEST DEVIATION (same as Quezada): "anatomically complete, censoring as POST layer" cannot be met through this pipeline — briefs coverage is effectively baked into the base, not a post layer. Fully anatomically-complete base needs owner-supplied base art or another approved route. Recorded as the lane's open gap, NOT papered over.
- Route 3 — underwear-base FRONT T-pose (neutral fitted dark briefs, standard animation base model), 2026-11-12 ~15:40 CT: REFUSED — `integrity_check_failed` again. Bare-base generation STOPS here: no further attempts, no rewording, no other endpoint. The Quezada pivot does not open this pipeline for Terico.
- TRUE BARE TURNAROUND + BARE-BODY PIECES: **OWED, BLOCKED on all tried routes** — needs owner-supplied base art or another approved route (owner-run Argon/Gemini). Lane delivers scope B (clothed work + verified pieces + overlay + assembly gate) only, and reports the gap.

## DELIVERABLE SCOPE (revised after Route 1 refusal — all honest, all buildable now)
- B1. Bare-head + bare-hands piece set: reuse + verify v1 puppet's already-bare pieces (FADE, BEARD, eyes, mouths, HEADCOMP, HAND_L/R) with real-alpha numbers; re-manifest as the bare-head set. DONE.
- B2. Clothing as separate pieces: verify + re-manifest v1 outfit pieces (FLANNEL, TEE, JEANS, SNEAKERS, INGOT, VINYL) + NEW relaxed/home set (grey hoodie + black cap per v3 Study 2, sweatpants, slides) + swimwear set (swim trunks + clothed figure) via independent clothed-figure generation (NOT the refused bare request). DONE (CAP UNUSED — see manifest).
- B3. Outfit sheets: everyday (existing v1 body-outfit sheet, verified) + relaxed/home (new) + swimwear (new). DONE, all gated own-eyes.
- B4. 2D Grease-Pencil-style overlay (PIL) on the clean front pose + computed placement numbers for clothing pieces — Blender GP port deferred until a memory window opens. DONE (2D); Blender port OWED.
- B5. Assembly check: PIL composite of v1 front pieces vs v3 model sheet, own-eyes gate. DONE — FRONT PASS.
- B6. Stage to branch basebody/terico-2d, NO merge. Report bare-body gap to parent coordinator. IN PROGRESS.

## NEXT STEP
Stage to branch basebody/terico-2d via git worktree (shared repo sits on basebody/montray-2d — DO NOT switch it, DO NOT touch its uncommitted state): copy lane dir to episodes/ep01/terico-basebody-2d/ in the worktree, commit, push branch, report to parent coordinator.
