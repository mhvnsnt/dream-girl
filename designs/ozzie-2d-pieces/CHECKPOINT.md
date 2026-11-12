# OZZIE 2D BARE-BODY + CLOTHING-PIECES LANE — CHECKPOINT
Workdir: `~/workspace/_cast-basebodies-20261112/ozzie-2d/`
Branch: `basebody/ozzie-2d` (stage only, NO merge — owner judges first)
Owner order: 15:13 CT Nov 12 — bare-body base + clothing as separate swappable pieces; realistic clothing changes (home wear, shirtless, swimwear).
Likeness lock: OZZIE BLACKHEART (Dion Blackhart). Real height 5'6" — NEVER 6'1". Blood always BLACK. 3 forms = hair/outfit layers on ONE form-independent bare body (BK base / BW wigged #BEAUWAY / DB zombie #DEADBEAU).

## Step 0 — Lane start (2026-11-12 ~15:23 CT)
- [x] Workdir created; CHECKPOINT.md created + updated after every step
- [x] Verified: 150 puppet pieces in `dream-girl/episodes/ep01/ozzie-puppet/pieces/` (clothed, placement reference only)
- [x] Method doc read (162 lines, origin/method/harmony-cutout); Harmony tools extracted to workdir/tools/harmony-cutout/ (5 files)
- [x] Refs extracted to workdir/refs/ (7 real photos + cutout-ozzie.png + dion-sheet-v1.webp); all viewed own-eyes
- [x] Repo canon checked: dream-girl/AGENTS.md read; CAST.md Dion forms + 5'6" canon + BIBLE skin-tone lock confirmed
- [x] Memory: 7.7Gi total; 139Mi free at start, 3.3Gi available ~15:40 CT — NO Blender yet (generation/cutting first)

## REFS — OWN-EYES VERIFIED
- cutout-ozzie.png (277x663): ZOMBIE form, grayscale, black blood drip, durag, Cuban chain, open vest over BARE MUSCULAR CHEST, cargo pants, boots. Full-body front, arms at sides.
- dion-sheet-v1.webp (APPROVED): Form 1 BASE = no wig, black durag, BARE chest, silver Cuban chain, black drip, piercings brow x2 / nose x2 / cheek x2, hoop earrings, age 28. Form 2 WIGGED = rainbow wig, cowboy hat, Scream tee, chains+bracelets, cargos. Form 3 ZOMBIE = matted rainbow hair, grey-green flesh, stitches, ripped black + fishnet. Sheet prints 6'1" — WRONG (real 5'6").
- Real photos: -1.jpg B&W shirtless selfie (BASE ref); -2.jpg zombie; -3.jpg wigged; fullbody-1.jpg masked, proportions only.
- Existing puppet convention: pieces are FULL-CANVAS 831x1989 RGBA planes. My pieces follow the same canvas.
- Existing puppet pieces own-eyes (assembly/front-pieces-contact-v1.png): HEADBASE = blank face, no features baked (method-clean). TORSO front = bare chest/abs BUT vest panels + suspender straps + belt baked in. ARM_L = full bare arm+hand; split UPPERARM/FOREARM set also exists (current). LEG_L + LEGS_PANTS = CLOTHED cargo pants — NO bare leg exists. BOOT = boot only, no bare foot. CHAIN/DURAG/HAIRBACK already separate. BK_TORSO = bare back BUT vest straps/panels + belt baked in.

## GENERATION ROUTES — OUTCOMES (one real attempt each; no reword/retry of a refused ask)
- ROUTE A — AI Horde img2img (tools/horde_ozzie_img2img.py, from cutout-ozzie.png, denoise 0.65, nsfw=true): job e421ce92-cb44-415b-a69c-60b178148d41, model stable_diffusion (no preferred anime model had workers), worker Tasar-RTX3060, censored=False. Output sheets/ozzie-bare-tpose-front-horde-a1.png (47,138 B, 320x832, actually webp bytes). GATE = FAIL on all four counts: NOT T-pose (arms stayed at sides), NOT bare (tank straps + pants re-added), NOT likeness (no durag, no piercings, no black drip, wrong chain, generic face, grey skin), bad hands/feet. Download needed curl fallback (urllib IncompleteRead x3). File marked UNUSED in manifest. Route A CLOSED for bare art (skill: Horde img2img cannot do pose changes without drifting — confirmed).
- ROUTE B — Gemini one-turn edit (gemini_edit.py, credential attached via surrogate): HTTP 403 Forbidden on an authenticated request. NOT re-attempted (doc-prescribed next step = credentials.request_api_access reconnect for custom.google-gemini — DESTRUCTIVE replacement + presents a secure card to the user; a subagent cannot do that unilaterally — FLAGGED FOR PARENT/OWNER). Route B BLOCKED.
- Built-in generator: NOT attempted — sibling Janae lane's standing refusal (integrity_check_failed) for the same bare-body ask; do not re-attempt a refused request class.
- likeness_gen.py: GONE — ~/workspace/trippedd-studio/ does not exist on disk.

## FALLBACK (honest, method-bound — TRUE BARE TURNAROUND OWED, never presented as done)
- Cut bare pieces that EXIST in approved art at full res (831x1989) from the puppet pieces. OWED (no bare source anywhere on disk): bare legs, bare feet, hips/lower torso below the waist. Assembly sheet shows the waist cut + labels the gap; nothing faked. T-pose sheet derived by rotating the separate arm pieces to arms-out at the shoulder pivot; gated own-eyes, labeled as a derived assembly.

## CUT RESULTS — TORSOS (tools/cut_torso.py; luminance split skin>=85, strap bands Telea-inpainted from same approved art, original strap pixels kept in vest; union coverage verified 0 uncovered px)
- DG_OZZIE_BARE_TORSO_FRONT.png (591,475 B, sha256 b224ad28819778d8, 197,149 px) — GATE PASS own-eyes: straps gone, no inpaint scar at gate scale, chest/abs read clean. Waist cut straight at y1015 (documented).
- DG_OZZIE_CLOTH_VEST_OPEN_FRONT.png (595,475 B, sha256 c86f6648f6cbd9d5, 119,500 px) — GATE PASS: panels + full diagonal straps with buckles.
- DG_OZZIE_CLOTH_BELT_FRONT.png (592,746 B, sha256 f3eef0a7c0d851ad, 39,085 px) — cut, not yet own-eyes gated (pending assembly view).
- DG_OZZIE_BARE_TORSO_BACK.png (468,821 B, sha256 a185e2bd6ab24b44, 190,300 px) — GATE PASS with noted limits: back suspenders removed via tools/fix_back_straps.py (per-row strap polygon, 55,055 px, inpainted); side edges carry 10–20px bites where dark back shading meets the vest-panel fringe (hidden when dressed; queued for the GP-overlay redraw pass). Waist cut straight at y910.
- DG_OZZIE_CLOTH_VEST_OPEN_BACK.png (489,520 B, sha256 1f86906b11e6095d, 66,205 px) — GATE PASS: two suspender straps + buckles + side panels; carries some grey shading fragments at panel inner edges (noted).
- DG_OZZIE_CLOTH_BELT_BACK.png (488,746 B, sha256 37d44e6dfbd33e52, 77,817 px) — cut, not yet own-eyes gated.
- Method notes: v1 cut (threshold 100) chewed the torso edges — redone at 85 (+7,406 edge skin px). The 121-px waist-dip strip (y1016–1022) belongs to the belt piece (waistband top edge). Back straps needed the polygon pass because grey-on-grey defeats the luminance split; the 5 auto strap components on the back were shading fragments, not the straps (verified by pixel sampling: strap body lum 52 survived un-inpainted at (560,550) until the polygon pass).

## ARTIFACTS
- sheets/ozzie-bare-tpose-front-horde-a1.png (47,138 B) — UNUSED, gate FAIL (Route A)
- assembly/front-pieces-contact-v1.png (179,649 B) — own-eyes inventory of 12 existing FRONT/BK pieces
- assembly/torso-components-v1.png, torso-clothmask-v1.png — cut analysis
- assembly/back-strap-L/R-zoom-v1.png — 3x strap measurement crops
- assembly/preview-*.png — per-piece white-bg previews
- tools/horde_ozzie_img2img.py, tools/cut_torso.py, tools/fix_back_straps.py
- refs/cutout-ozzie-white-640x1536.jpg (141,338 B) — Horde source
- pieces/bare-body/DG_OZZIE_BARE_TORSO_FRONT.png + _BACK.png (see CUT RESULTS)
- pieces/clothing/DG_OZZIE_CLOTH_VEST_OPEN_FRONT.png + _BACK.png, DG_OZZIE_CLOTH_BELT_FRONT.png + _BACK.png

## Next step (exact)
Adopt remaining pieces: arms (UPPERARM/FOREARM L/R — check wrist bracelet, separate it if baked in), HEADBASE + face features (already separate), legs/pants/boots/chain/durag/wig/hat/tee/zombie-outfit as clothing (copy with provenance + hashes); then build the front bare assembly composite + T-pose rotation + outfit sheets; then ONE Horde attempt each for relaxed/home + swimwear (CLOTHED asks); then manifest + stage to basebody/ozzie-2d.

## RESUME — successor lane (2026-11-12 ~22:25 CT)
- Predecessor's checkpoint was STALE: adoption + assemblies were already done on disk (21:51–21:58) but never recorded. Verified from disk: 19 bare-body pieces + 32 clothing pieces adopted, PROVENANCE.json present, sheets ozzie-bare-front/back/tpose-assembly-v1.png built. Adoption step DONE — verified, not redone. TORSO_FRONT hash differs from checkpoint (47cce17e vs b224ad28; fix_front_straps.py ran after the checkpoint write).
- OWN-EYES GATE of v1 assemblies (this lane, NOT a pass as full assemblies):
  * FRONT: torso side wedges — white bites through pec/lat + lower abs edges (vest-panel cut, no skin drawn under panels); elbow gap ~9px (ELBOW_DY=18 wrong vs measured tiling); wrist band = flat grey rectangle w/ hard edges + dark edge blobs; neck-side white notches (inherited).
  * BACK: 4 suspender-buckle ghosts clearly visible (rect outlines + Telea halo) + side bites + same wrist/elbow issues. Checkpoint's "GATE PASS with noted limits" UNDERSTATES the back — buckles are plainly visible.
  * T-POSE: arms rotate correctly; same gaps/bands; head/face centered (measured cx 414.5 = canvas center; off-center look is source-art asymmetry).
  * Face pieces measured centered (eyes cx 414.5, brow 413, mouth 416.5).
- REPAIR RUNNING: tools/fix_torso_v2.py — back-torso buckle masks (4 rects, dilated 12, Telea 18) + hole-fill via morphological closing (front k61, back k41, Telea 25) + forearm wrist-band Telea re-fill w/ 8px feathered top edge (all 4 forearms); ELBOW_DY 18 -> 2 in rebuild. Flat-grey fills are honest stand-ins; GP-overlay redraw remains the true fix for missing skin.

## RESUME — successor lane, continued (~23:00 CT)
- V2 REPAIR (tools/fix_torso_v2.py): back buckles masked+Telea (16,822 px), holes filled (back 8,090 px k41, front 16,639 px k61). V2 gate: buckles GONE, torso solid, elbows closed — BUT Telea wrist fill went BLACK at band centre (mean lum 57 vs skin ~125). REGRESSION, caught own-eyes, not shipped.
- V3 WRIST (tools/fix_wrist_v3.py): per-column gradient fill, donors = clean forearm rows 895-925 above + matching HAND rows 1030-1060 below; outline preserved; feathered top edge. Mean lum now 133-139 (skin range). Residual: 2-3px dark chain-knot remnants at wrist silhouette edges (covered by bracelet when dressed).
- V3 ASSEMBLIES (tools/build_assembly_v3.py, ELBOW_DY=2): GATE PASS with noted limits — front/back/T-pose read as one bare upper body; residuals: flat fill patches visible at zoom on pecs/lats (no hatch in filled skin), neck-side white notches (inherited from puppet set), small T-pose shoulder gap. TRUE bare turnaround still OWED: bare legs/feet/hips below waist have NO source anywhere on disk.
- FORM ARMS ADOPTED (tools/adopt_form_arms.py, PROVENANCE.json now 46 entries): BW_FOREARM_L/R (fused, bracelet baked in), DB_UPPERARM_L/R, DB_FOREARM_L/R (fused). DB headbase verified face-BAKED-IN (14,439 dark px eye band vs 1,957 blank base) — no separate DB face features.
- OUTFIT SHEETS (tools/build_outfits.py) — ALL GATE PASS own-eyes:
  * ozzie-outfit-base-front-v1: full dressed base; BELT FRONT now GATED PASS (covers waist gap y1015-1050, reads clean). Bracelets sit correctly at wrists.
  * ozzie-outfit-base-back-v1: BELT BACK GATED PASS. Residuals: neck seam line (inherited), vest side panels flap past torso at waist (piece shape).
  * ozzie-outfit-beauway-front-v2: BW forearms re-placed inward 25px/up 10px (v1 floated 15-27px off the sleeves — measured sleeve/forearm runs). Now continuous. Hat top slightly clipped by sheet title text (cosmetic).
  * ozzie-outfit-deadbeau-front-v2: DB legs+boots up 55px (waist gap was 27-78px by column; v1 showed a white band at the waist). Gap closed.
- OUTFIT BACKS for BW/DB: OWED — no BW/DB back torso pieces exist in the puppet set.

## HORDE CLOTHED ATTEMPTS (successor lane, ~23:35 CT — tools/horde_ozzie_clothed.py)
Source: refs/ozzie-base-front-640x1536.jpg (dressed base-front outfit sheet), denoise 0.55, model stable_diffusion (only model with workers; no preferred anime model available). NOTE: model returned 512x512 despite 640x1536 requested — aspect squash is part of both failures.
- RELAXED/HOME (job d88d19d2-47c3-49dc-86b5-5d891f6c1507, sheets/ozzie-relaxed-home-horde-a1.png, 59,662 B): GATE FAIL — generic face, no durag, no piercings, no green eyes, pale grey skin; no tank top/sweatpants (kept a mangled vest/pants/boots); arms truncated at elbows, hands missing, squashed proportions. Marked UNUSED.
- SWIMWEAR (job 11f3dce3-c8e5-4b1c-aef0-a2b6e937375e, sheets/ozzie-swimwear-horde-a1.png, 56,126 B): GATE FAIL — no face at all (sunglasses + white mouth blob), no durag/piercings; NOT swim shorts (black pants + boots kept), no beach; hands are mangled claws; chibi squash. Marked UNUSED.
- VERDICT: Horde img2img CANNOT hold this likeness/pose/outfit — same failure family as Route A (bare) and sibling Janae's swimwear attempts (black frame / null download). NO retries: one attempt each was the order, and rewording a failed ask class is not the method. Relaxed/home + swimwear sheets remain OWED — need a likeness-holding route (Gemini reconnect is still flagged for parent/owner; Route B 403).
