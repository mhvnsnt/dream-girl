# CHECKPOINT — Tammy 2D Bare-Body Pieces + Clothing Pieces Lane
Lane: TAMMY 2D BARE-BODY PIECES + CLOTHING-PIECES (Dream Girl)
Workdir: ~/workspace/_cast-basebodies-20261112/tammy-2d/
Branch: basebody/tammy-2d (stage only, NO merge — owner judges first)
Started: 2026-11-12 ~15:23 CT | Owner order 15:13 CT Nov 12

## Owner order (verbatim scope)
Characters change clothes — relaxed wear at home, less clothes, swimwear at the beach — it has to feel realistic. Build the BARE-BODY base model AND the clothing items as separate pieces, plus the outfit sheets as before. This lane is Tammy's 2D set (FLA-style cutout pieces, Harmony method).

## Step 0 — Verification (DONE 15:23 CT)
- Base-body sheet v1 EXISTS on main: ~/workspace/dream-girl/designs/tammy-basebody-sheet-v1.jpg
  - Size 362,632 B, md5 b56d01d857c6df202aab781b5bea7adc, 2048x1143 RGB — matches brief.
  - STATUS: ASSEMBLED FALLBACK, NOT a true bare turnaround. Deconstructed pieces from wardrobe2 Panel 03 (FRONT view only), clothed settei as proportions ref. KNOWN GAPS: pelvis piece still wears the pink bikini bottom from its source sheet; front-view only.
- 9 owner-sent portraits verified present in ~/workspace/user/files/ (1000183491_1_3fee.webp, 1000183489_2_370h.webp, 1000183492_3_tvog.webp, 1000183496_4_wip8.webp, 1000183458_5_5gwk.jpg, 1000183447_6_wrr3.png, 1000183136_7_8ms5.png REAL, 1000183137_8_yq2d.png REAL, 1000183141_9_3aqb.png REAL).
- Wardrobe sheets 1–4 + 5–15 present in designs/ (verified by ls).
- Rig kit present: designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg.
- Memory: 2,522 MB available, 129 MB free — Blender is SCARCE. No Blender renders in this lane until a memory window opens. Generation/cutting first.
- Tools: PIL 10.2.0, numpy, cv2 available. No ImageMagick binary found on PATH (which convert/magick returned nothing) — PIL/cv2 are the cutting tools.
- Harmony tools path ~/workspace/_harmony-cutout-method-20261112/tools/harmony-cutout/ — NOT FOUND on first check (find still running, see below).
- BASEBODY-CHECKPOINT.md read: PENDING (backgrounded find/cat still running).

## Step 1 — Base-body pieces CUT (DONE ~15:45 CT)
Script: cut_pieces.py (PIL/cv2, no generation, no Blender). Source md5 b56d01d857c6df202aab781b5bea7adc.
24 pieces in pieces/ + pieces/MANIFEST-pieces-v1.json. ALL binary alpha (semi=0 on every piece).
- Body (8, Panel A): torso, upperarm L/R, forearm+hand L/R, pelvis-BIKINI (GAP: clothed, not bare), thigh R (ends at knee — NO shin/foot R), thigh+shin L (one piece, TRUNCATED at panel edge y=716 — NO foot L).
- Heads (4 plates): Eye-Roll face plate (features baked — plate, not base), bald front/side bases (small features baked — M1 deviation flagged), bald profile.
- CLEAN HEAD BASE (front): Eye-Roll silhouette, features flat-filled with LOCAL sampled skin (6px ring median, feathered 4px). Telea inpainting TRIED and REJECTED (smeared liner/lip colour, cheek smudge; assembly diff 3.93→7.98). Local fill: face assembly mean diff 3.52, 71px>60. Faint band visible on the UNMOUNTED base only — cosmetic, noted; base is never shown without features.
- Features (6, skin-difference masks from Eye-Roll face): EYE L/R, BROW L/R (brow pieces carry her brow-piercing dots), NOSE, MOUTH. Skin ref RGB (189,122,95).
- Hair (5, cobalt blue wig): bangs front, bangs side, drape front, drape 3/4, drape side.
- ASSEMBLY CHECK (2D gate, own-eyes + numeric): body pieces pasted at sheet offsets reproduce Panel A exactly (remaining diff = title/label text only, not pieces). Face: clean base + 6 features reproduces Eye-Roll face (mean diff 3.52). PASS.
- GAPS standing: no true bare pelvis (bikini bottom), no shin/foot R, no foot L, ears fused to head plates (no separate EAR L/R pieces cuttable from this source), bald bases carry small baked features (M1 deviation — clean base above is the fix for FRONT view only).
- Harmony tools path corrected: scripts are at ~/workspace/_harmony-cutout-method-20261112/scripts/ (not tools/harmony-cutout/). Blender scaffold + audit script DEFERRED — memory 2.5GB avail / 129MB free, Blender not run in this lane per brief; 2D gate done instead. Audit A5 (paired EAR) will FAIL honestly until separate ears exist; A7 (real alpha) passes on all 24 pieces by PIL check.

## Step 2 — Clothing pieces v1: swimwear / wigs / accessories (DONE)
Script: cut_clothing.py. 17 pieces in clothing/ + clothing/MANIFEST-clothing-v1.json (md5 ef06083c33ffce84691a5557597bd2a7). Sources: wardrobe1 (jet-black hair & horror-mask bikini), wardrobe2 (platinum blonde hair & pastel pink halter bikini), Panel 03 standalone pieces + Panel 02 hair layers.
- Swimwear: pink bikini top/bottom front, pink bikini bottom back (tie bow; outline-only piece — dome interior IS sheet-bg colour in the source, no fill invented), horror-print bikini top/bottom.
- Footwear: black sock + combat boot L/R. Hands: separated palm-view hands L/R with rings + long nails. Accessories: spiked choker, clown phone case.
- Wigs: platinum blonde framing front / 3-4 / back drape; jet-black framing front / 3-4 / back drape. Black framing wigs: face removed by convex-hull skin-silhouette subtraction (v2 dilate+fill_holes left eye remnants — winged liner touches the hairline).
- Method notes: pale pink sits only ~34 from sheet bg, blonde only ~38 — palette keys MUST be gated by dist-to-bg > 15 (ungated key selected the whole background — v1 defect, transp 0.0%). Label-text removal took 4 versions (component-drop failed — text MERGED with garment via JPEG bleed; ink-zeroing left hollow letter outlines; edge-zone geometry with run-length detector ≥6 consecutive garment-key pixels; tuple-order bug — EDGE constants were (x0,y0,x1,y1) while zero_above_edge expects (x0,x1,y_top,y_bot)). All four bikini pieces verified text-free by pixel counts + own-eyes contact sheets.
- Scale: P03 pieces are 0.673x the basebody Panel A scale (P03 torso 99px vs Panel A 147px); scale P03 clothing by 1.4857x to layer on the Panel A body.

## Step 2b — Clothing pieces v2: everyday + relaxed/home (DONE)
Script: cut_clothing2.py. 25 pieces in clothing/ + clothing/MANIFEST-clothing-v2.json (md5 368152b4fe7a2b2e443ec3572e4ee065). Sources: wardrobe4 (curly blonde fro & underboob crop tee, 2048×1143), sheet5 (royal blue hair & gothic filigree dress, 2080×1136).
- Relaxed/home: navy "BABY GIRL" crop tees (front/side/front-alt/side-alt/back); navy briefs (front/mid/right); "BABY GIRL" flame-print tee front, worn-figure cut (1245 flame px of 11428 opaque — print verified intact; two tiny blonde curl tips at top corners + 1–2px skin sliver at bottom edge remain, negligible, noted). P03 standalone tees are PLAIN navy (no print in source — verified by sampling); the print lives only on the worn front figure (scale ~0.94x vs P03 tees).
- Fro wig (wardrobe4 P02): front crown, side crown, back volume. Fro colour is yellow-blonde (241,217,151), NOT platinum (dist 58 — v1 fro cuts came out nearly empty, 99.3% transparent). Fix: `notbg` key (dist-to-bg > 25, NO hole-fill — curl gaps are real transparency). Small shadowed-neck remnant at the bottom of the front fro's face hole (sits over the puppet's neck when worn; further surgery would eat the fro's shadow curls — accepted, noted).
- Everyday: gothic filigree dress front (white filigree kept), gothic pelvis skirt, shin+boot L/R (skin shin + boot, one piece each — they plug the base-body SHIN/FOOT gaps at P03 scale), spiked choker s5 variant, plush bear ninja crossbody bag, peace-sign hands L/R, drawing tablet + stylus.
- Blue bangs, straight-across style (sheet5 P02, different from v1 side-swept): front, 3/4, side; cobalt blue sampled (41,82,162). The 3/4 and side pieces trim short because the "strands" below are actually background (verified by sampling (950,910) = bg) — pieces are complete.
- Tee/briefs skin-removal fix rounds: skin-exclusion threshold 30 → 55 (underboob skin runs 12–45 from face-skin ref; navy/flame stay >80 away), then `zero_below_navy` geometry (v1 plain distance key matched the dark-brown underboob crease, dist 50 to navy centre — fixed with blue-dominant navy key: B−R > 8 AND dist-to-navy < 70). Verified: front tee 155×91 → 155×80, briefs front transparency 26.7% → 47.0%, own-eyes clean.
- Skipped as duplicates (noted, not re-cut): P03 deconstructed body pieces (same as basebody), w4 thighs/arms/hands (duplicates of base/w2 pieces), sheet5 blue drapes (v1 has drapes).

## Step 3 — Grease Pencil overlay (2D) + rig manifest + clothing fit tests (DONE ~22:05 CT)
Script: build_overlay_manifest.py.
- Overlay overlay/tammy2d_overlay_cleanpose_v1.png (107,073 B, md5 60485058823e45a1b07f8f09a00628dd): Panel A body assembled at sheet offsets, outer contours traced (computed trace, 27 contours), + frame border + safe area 90% + center cross + field guides. Own-eyes: trace follows the assembled body exactly. This is the 2D placement basis; Blender GP overlay + scaffold remain deferred (memory 2.3 GB avail at staging time — no Blender run in this lane per brief).
- Rig manifest PIECE-MANIFEST.json (43,563 B, md5 fd8c502b29ff06891f487a0fddc2fad7): 66 pieces (base 24 + cloth v1 17 + cloth v2 25) with draw order, pegs, pivots, hierarchy (MASTER_PEG → pelvis/spine/neck/head; thigh→shin→foot; shoulder→forearm→hand), scale factors (P03_to_PanelA 1.4857), draw-order rule (HAIR_FRONT 30 > MOUTH 25 > EYE 23 > CLOTH 26 > BODY 10; boots 15 over shins 14), 7 gaps listed, assembly-check record (body PASS, face PASS, 2D gate).
- Fit tests (P03 scale, canvas y550..1143 so the head + wig fit; all three own-eyes PASS):
  - overlay/tammy2d_fit_bikini_v1.png (119,369 B, md5 b789c40b585a8eb735a041feec7854ba): Panel A body at P03 scale + pink bikini top/bottom + L boot + blonde framing wig. Bikini top nudged up 15px after v1 (cups sat low); bottom sits exactly on the pelvis.
  - overlay/tammy2d_fit_hometee_v1.png (120,991 B, md5 13a3e9117111c0724137699d6e331356): clean body (no bikini underneath — v1 copied fit1 and pink peeked at the briefs' sides) + print tee + briefs + fro. Tee nudged down 25px after v1 (ended above the underbust).
  - overlay/tammy2d_fit_dress_v1.png (132,724 B, md5 26483c268dd57ff49990b55f7f9e0cee): gothic dress + gothic skirt over the pelvis (dress hem ends at the hip — without the skirt the pink bikini-bottom pelvis showed at the crotch) + blue bangs + blue drape behind the head + L boot.
  - Head-placement fix (v2 of the fit code): the face plate is chin-anchored (chin at sheet y748, plate-relative chin y~200) — placing by the plate bottom pushed the head ~50px too high because of the plate's long neck. The baked "Eye-Roll" label text at the plate's lower-left (x0-52, y190-260) is zeroed for display only; the piece file keeps it. The blue drape is a SOLID panel (no face hole) — it must be pasted BEFORE the face; pasting it after covered the whole face (v2 defect, caught own-eyes, fixed). Bangs use a per-wig hole fraction (fringe pieces 0.70). The deconstructed gaps between upper arms and forearms are BY DESIGN (source deconstructed layout; the rig's pegs join them).

## Step 4 — Outfit sheets (DONE ~22:10 CT)
Script: build_sheets.py. Three sheets, 2048×1143, wardrobe-sheet format (assembled puppet 1.5x + separated pieces on checkerboard + labels + footer). All own-eyes checked (titles/labels fixed after v1: titles were cut off at 54pt, labels truncated mid-word and front/back indistinguishable — now 46pt titles, labels strip the 'cloth ' prefix, front/back kept).
- sheets/tammy2d_outfit_beach_pinkbikini_v1.jpg (260,533 B, md5 e2d059bb9f0308f21be2d93c26948b63): BEACH — pink bikini + platinum blonde (bikini top/bottom front, bottom back, blonde framing front + back drape, boots L).
- sheets/tammy2d_outfit_home_croptee_v1.jpg (251,517 B, md5 d59b307aace4a8b2bc82775f4c8da5dd): HOME — BABY GIRL crop tee + curly fro (print tee, plain navy tee, briefs, fro front + back, gamecube prop).
- sheets/tammy2d_outfit_everyday_gothicdress_v1.jpg (279,167 B, md5 54c38a072fddc6ed27653efec0b20733): EVERYDAY — gothic dress + cobalt blue (dress, skirt, blue bangs front + 3/4, choker s5, bear ninja bag).

## Step 5 — Staging (DONE ~22:25 CT)
Staged the full workdir to branch basebody/tammy-2d in the dream-girl repo (from origin/main f16e32d), NO merge (owner judges first). Staging path in repo: production/tammy-2d/ (alongside production/agent-studio, production/backgrounds, production/comp). Worktree at ~/workspace/_cast-basebodies-20261112/tammy-2d-repo (sibling-lane convention) — the shared working tree (industry-pullin, uncommitted work) was NOT touched. First /tmp worktree attempt failed ("Could not reset index file to revision 'HEAD'") — branch was created but the checkout was incomplete; cleaned up and re-created on the workspace filesystem, which worked.
- Commit: a94537a "Tammy 2D bare-body + clothing pieces (Harmony cutout set)", pushed to origin/basebody/tammy-2d.
- VERIFIED from origin (read-back): 84 files under production/tammy-2d/; PIECE-MANIFEST.json md5 fd8c502b29ff06891f487a0fddc2fad7, beach sheet md5 e2d059bb9f0308f21be2d93c26948b63, fit-dress md5 26483c268dd57ff49990b55f7f9e0cee — all match local.
- NEXT STEP: report to the parent coordinator; owner judges the set on the branch. Still OWED (not forced): true bare turnaround (FRONT/3-4/SIDE/BACK) — only when a genuinely open route exists; Blender GP overlay + scaffold deferred (memory).

## Artifacts
- pieces/ — 24 PNGs + MANIFEST-pieces-v1.json (md5 e884c729f0fd4890f058ffc156107ed0). All binary alpha (semi=0).
- clothing/ — 42 PNGs + MANIFEST-clothing-v1.json (ef06083c33ffce84691a5557597bd2a7) + MANIFEST-clothing-v2.json (368152b4fe7a2b2e443ec3572e4ee065). All binary alpha (semi=0).
- overlay/ — tammy2d_overlay_cleanpose_v1.png (107,073 B, 60485058823e45a1b07f8f09a00628dd), tammy2d_fit_bikini_v1.png (119,369 B, b789c40b585a8eb735a041feec7854ba), tammy2d_fit_hometee_v1.png (120,991 B, 13a3e9117111c0724137699d6e331356), tammy2d_fit_dress_v1.png (132,724 B, 26483c268dd57ff49990b55f7f9e0cee).
- sheets/ — tammy2d_outfit_beach_pinkbikini_v1.jpg (260,533 B, e2d059bb9f0308f21be2d93c26948b63), tammy2d_outfit_home_croptee_v1.jpg (251,517 B, d59b307aace4a8b2bc82775f4c8da5dd), tammy2d_outfit_everyday_gothicdress_v1.jpg (279,167 B, 54c38a072fddc6ed27653efec0b20733).
- PIECE-MANIFEST.json — 66 pieces (43,563 B, fd8c502b29ff06891f487a0fddc2fad7).
- Scripts: cut_pieces.py, verify_face.py, cut_clothing.py, cut_clothing2.py, build_overlay_manifest.py, build_sheets.py. Workdir total 3.0 MB.

## Likeness lock (binding)
Face ROUND, full cheeks, soft rounded chin, SHORT lower face; eyes LARGE DARK BROWN, heavy lashes, wide-set; brows THIN arched dark; nose BROAD, ROUNDED tip, PROMINENT; lips FULL glossy medium-brown; skin WARM MEDIUM-BROWN, never lightened; cross tattoo under eye/on chest, septum ring, nose studs, spiked choker. Hair = WIGS, interchangeable (blue main, black focus, pink, blonde). Body thick/curvaceous, never slimmed. EARRING LAW: NO hoops ever — ears covered by hair; base sheets = bare ears.
Rules: ONE THING PER PIECE — clothing NEVER baked into base body. NEVER use the model as its own reference — approved portraits + sheets only. Gate every piece own-eyes vs approved refs before reporting done. Fresh filenames, never text-only claims. NO video clips (stop order covers videos; pieces/sheets continue).
