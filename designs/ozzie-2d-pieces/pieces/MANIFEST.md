# OZZIE 2D — BARE-BODY + CLOTHING PIECES — MANIFEST
Lane: Dream Girl / Ozzie Blackheart (Dion Blackhart) 2D set, Harmony cutout method.
Workdir: `~/workspace/_cast-basebodies-20261112/ozzie-2d/` — staged to
`designs/ozzie-2d-pieces/` on branch `basebody/ozzie-2d` (NO merge — owner judges first).
Status date: 2026-11-12 ~23:40 CT (successor lane; predecessor interrupted by runtime restart).

## LIKENESS LOCK
- OZZIE BLACKHEART (Dion Blackhart). Real height **5'6" — NEVER 6'1"** (sheet prints 6'1", wrong).
- Blood always BLACK. 3 forms = hair/outfit layers on ONE form-independent bare body:
  BK base / BW wigged #BEAUWAY / DB zombie #DEADBEAU.
- Skin-tone lock: never lighten him. Green eyes, black durag, piercings (brow x2 / nose x2 / cheek x2),
  hoop earrings, silver Cuban chain.
- All pieces are full-canvas 831x1989 RGBA planes (puppet convention).

## PLACEMENT CONSTANTS (measured, gated)
- HEAD_DY +20 (head group down 20px; neck gap inherited from approved puppet set)
- ARM_DX 20px inward, ARM_DY -5px (deltoid caps tuck to torso)
- ELBOW_DY +2 (v1 used +18 and opened a 9px elbow gap — measured tiling: upperarm bottom y839, forearm top y830)
- Shoulder pivots (T-pose): L (679, 548), R (149, 548)
- BW forearms: inward 25px, up 10px from bare-arm placement (sleeve tuck, measured)
- DB legs + boots: up 55px (waist gap was 27-78px by column)

## PIECE INVENTORY — 56 pieces (19 bare-body + 37 clothing)
Full hashes: `pieces/PROVENANCE.json` (46 adopted entries; cut pieces recorded below).
Sizes/hashes verified from disk 2026-11-12 ~23:40 CT.

### Bare body (pieces/bare-body/) — 19
| file | bytes | sha256[:16] | opaque px |
|---|---|---|---|
| DG_OZZIE_BARE_TORSO_FRONT.png | 563279 | e7c8b6dc6c7a6cfa | 213788 |
| DG_OZZIE_BARE_TORSO_BACK.png | 458247 | e950243a42009efd | 200777 |
| DG_OZZIE_BARE_HEADBASE_FRONT.png | 264313 | 52da7c5c4de8191d | 102474 |
| DG_OZZIE_BARE_HEADBASE_BACK.png | 128944 | 9858c2443f02062a | 57647 |
| DG_OZZIE_BARE_UPPERARM_L_FRONT.png | 57187 | 8fe746f59155bac0 | 21568 |
| DG_OZZIE_BARE_UPPERARM_R_FRONT.png | 56661 | b899d8ef701537cf | 21295 |
| DG_OZZIE_BARE_UPPERARM_L_BACK.png | 83460 | dfd5f9cf3c156073 | 41217 |
| DG_OZZIE_BARE_UPPERARM_R_BACK.png | 83161 | be671738c881309e | 40885 |
| DG_OZZIE_BARE_FOREARM_L_FRONT.png | 58848 | 478805cf3ac8b245 | 14538 |
| DG_OZZIE_BARE_FOREARM_R_FRONT.png | 59095 | f1f50e8c88545cbe | 14931 |
| DG_OZZIE_BARE_FOREARM_L_BACK.png | 61508 | fa6541f1eadc833e | 17376 |
| DG_OZZIE_BARE_FOREARM_R_BACK.png | 64729 | 0d2e3a0e2b8a8f47 | 18079 |
| DG_OZZIE_BARE_HAND_L_FRONT.png | 63150 | 8a94f503594329a6 | 13578 |
| DG_OZZIE_BARE_HAND_R_FRONT.png | 63239 | 710ea01e592ce495 | 13816 |
| DG_OZZIE_BARE_HAND_L_BACK.png | 64275 | c6c697f411afbffd | 10348 |
| DG_OZZIE_BARE_HAND_R_BACK.png | 65083 | 793a331e471ef5df | 10419 |
| DG_OZZIE_BARE_EYE_OPEN_FRONT.png | 52857 | f40fb029c3335566 | 15090 |
| DG_OZZIE_BARE_BROW_NEUTRAL_FRONT.png | 35310 | cc7d8d6dc73e89e7 | 7645 |
| DG_OZZIE_BARE_MOUTH_REST_FRONT.png | 42235 | 36e4c8cd545dd0a6 | 10581 |

### Clothing + form layers (pieces/clothing/) — 37
| file | bytes | sha256[:16] | opaque px |
|---|---|---|---|
| DG_OZZIE_CLOTH_VEST_OPEN_FRONT.png | 595212 | abb923de23337bfb | 125826 |
| DG_OZZIE_CLOTH_VEST_OPEN_BACK.png | 489520 | 1f86906b11e6095d | 80160 |
| DG_OZZIE_CLOTH_BELT_FRONT.png | 592746 | f3eef0a7c0d851ad | 39085 |
| DG_OZZIE_CLOTH_BELT_BACK.png | 488746 | 37d44e6dfbd33e52 | 77817 |
| DG_OZZIE_CLOTH_PANTS_CARGO_FRONT.png | 355748 | 336abe646fbd7859 | 202320 |
| DG_OZZIE_CLOTH_PANTS_CARGO_LEG_L_FRONT.png | 185137 | a1511e313359998f | 122422 |
| DG_OZZIE_CLOTH_PANTS_CARGO_LEG_R_FRONT.png | 189690 | f3bf22344491f58d | 123949 |
| DG_OZZIE_CLOTH_PANTS_CARGO_LEG_L_BACK.png | 194825 | cd32bdebd668b118 | 127395 |
| DG_OZZIE_CLOTH_PANTS_CARGO_LEG_R_BACK.png | 155106 | 9a2466aefa6c2d7f | 119628 |
| DG_OZZIE_CLOTH_BOOT_L_FRONT.png | 128140 | 48cf804cca681cf9 | 40763 |
| DG_OZZIE_CLOTH_BOOT_R_FRONT.png | 127688 | 67ba06a36467c00c | 40763 |
| DG_OZZIE_CLOTH_BOOT_L_BACK.png | 94269 | 0ba5cbc227f789da | 35479 |
| DG_OZZIE_CLOTH_BOOT_R_BACK.png | 92237 | 31bcec054f2d94b8 | 35475 |
| DG_OZZIE_CLOTH_CHAIN_CUBAN_FRONT.png | 121619 | 69673d158eed9c93 | 30397 |
| DG_OZZIE_CLOTH_DURAG_FRONT.png | 109347 | 9a8643ffcd7ee261 | 36373 |
| DG_OZZIE_CLOTH_DURAG_BACKKNOT_FRONT.png | 84894 | fbc4e69e17c5f721 | 26145 |
| DG_OZZIE_CLOTH_BRACELET_CHAIN_L_FRONT.png | 69548 | ed9d99b058220617 | 2644 |
| DG_OZZIE_CLOTH_BRACELET_CHAIN_R_FRONT.png | 70357 | f9f35674a16416b3 | 2653 |
| DG_OZZIE_CLOTH_BRACELET_CHAIN_L_BACK.png | 74755 | ab689644bc734f9b | 4132 |
| DG_OZZIE_CLOTH_BRACELET_CHAIN_R_BACK.png | 75912 | d7633f95f56c3d5b | 4233 |
| DG_OZZIE_FORM_BW_WIG_FRONT.png | 364745 | 3b43cd5c03a5dfa4 | 171917 |
| DG_OZZIE_FORM_BW_WIG_BACK.png | 138097 | aae0e5ff26cc178c | 58816 |
| DG_OZZIE_FORM_BW_HAT_FRONT.png | 30215 | 51bbb3692d0ababf | 36694 |
| DG_OZZIE_FORM_BW_HAT_BACK.png | 37793 | 56be665ef04b5705 | 58042 |
| DG_OZZIE_FORM_BW_TEE_SCREAM.png | 646154 | 1bd31a84033cf4c8 | 275757 |
| DG_OZZIE_FORM_BW_FOREARM_L.png | 78093 | f639ad4e6a788e86 | 28116 |
| DG_OZZIE_FORM_BW_FOREARM_R.png | 78695 | c9bd11c61cec658f | 28747 |
| DG_OZZIE_FORM_DB_HEADBASE.png | 195885 | 6db12f0334339a1f | 76938 |
| DG_OZZIE_FORM_DB_TORSO.png | 475060 | b0e7a0ee55638312 | 267743 |
| DG_OZZIE_FORM_DB_LEG_L.png | 179651 | 21b269ccbb33ff0e | 113149 |
| DG_OZZIE_FORM_DB_LEG_R.png | 155334 | 4298fc8effa8259c | 112089 |
| DG_OZZIE_FORM_DB_BOOT_L.png | 104101 | ac17a0dc8c57962b | 38017 |
| DG_OZZIE_FORM_DB_BOOT_R.png | 97809 | 9bdd1fb5006ad62f | 34676 |
| DG_OZZIE_FORM_DB_UPPERARM_L.png | 76359 | 7cb60141900a2f4d | 24309 |
| DG_OZZIE_FORM_DB_UPPERARM_R.png | 76935 | 7d20f87784a62428 | 24561 |
| DG_OZZIE_FORM_DB_FOREARM_L.png | 78990 | 38f8bb7fc5fd7778 | 25911 |
| DG_OZZIE_FORM_DB_FOREARM_R.png | 79255 | 7f993c058d7ef91a | 25713 |

Notes:
- Torso front/back are CUT pieces (tools/cut_torso.py + fix_back_straps.py + fix_torso_v2.py):
  front waist cut straight at y1015; back waist cut at y910. Strap/buckle removal + hole-fill, see below.
- Forearms: split from fused forearm+hand at wrist y1018 (tools/adopt_pieces.py); wrist chain
  separated into the BRACELET pieces (tools/separate_bracelet.py + fix_bracelet_drape*.py).
- BW forearms are fused forearm+hand with the wrist chain BAKED IN (never separated).
  DB forearms are fused forearm+hand, wrist chain baked in. DB headbase has its zombie face BAKED IN.
- BW torso carries the tee sleeves (no separate BW upperarms exist in the puppet set).

## SHEETS (gated own-eyes — sheets/)
| sheet | verdict |
|---|---|
| ozzie-bare-front-assembly-v3.png | PASS w/ noted limits (see Residuals) |
| ozzie-bare-back-assembly-v3.png | PASS w/ noted limits |
| ozzie-bare-tpose-assembly-v3.png | PASS w/ noted limits (derived rotation, labeled) |
| ozzie-outfit-base-front-v1.png | PASS — everyday outfit, full body |
| ozzie-outfit-base-back-v1.png | PASS — belt back gated here |
| ozzie-outfit-beauway-front-v2.png | PASS — #BEAUWAY |
| ozzie-outfit-deadbeau-front-v2.png | PASS — #DEADBEAU |
| ozzie-bare-tpose-front-horde-a1.png | UNUSED — Route A gate FAIL (see Generation routes) |
| ozzie-relaxed-home-horde-a1.png | UNUSED — Horde home gate FAIL |
| ozzie-swimwear-horde-a1.png | UNUSED — Horde swimwear gate FAIL |

## GATES (successor lane, own-eyes)
- v1 assemblies: NOT a pass — white side wedges, 9px elbow gap, 4 back-buckle ghosts,
  flat-grey wrist bands w/ dark edge blobs. (Predecessor checkpoint overstated the back torso gate.)
- v2 repair: buckles gone, holes filled, elbows closed — BUT Telea wrist fill went BLACK
  (mean lum 57 vs skin ~125). Regression caught own-eyes, not shipped.
- v3: per-column gradient wrist fill (donors: forearm rows 895-925 + hand rows 1030-1060),
  mean lum 133-139. Front/back/T-pose PASS with noted limits.
- Belt front + back: GATED PASS in the outfit sheets (waist gap y1015-1050 covered).

## GENERATION ROUTES — all closed or blocked, none retried
- ROUTE A (AI Horde img2img, bare): job e421ce92, stable_diffusion. FAIL on all four counts
  (not T-pose, not bare, not likeness, bad hands/feet). CLOSED for bare art.
- ROUTE B (Gemini one-turn edit): HTTP 403 on authenticated request. Next step per doc =
  credentials.request_api_access reconnect for custom.google-gemini (DESTRUCTIVE + secure card
  to user; subagent cannot do unilaterally). FLAGGED FOR PARENT/OWNER. Not re-attempted.
- Built-in generator: NOT attempted (sibling Janae lane standing refusal integrity_check_failed
  for the same bare-body ask; do not re-attempt a refused request class).
- HORDE CLOTHED (successor lane): home job d88d19d2 + swimwear job 11f3dce3, stable_diffusion
  (only model with workers), denoise 0.55, source = dressed base-front sheet. BOTH FAIL:
  home = generic face, no durag/piercings, pale skin, arms truncated, no tank/sweatpants;
  swimwear = no face at all, black pants+boots kept, no beach, claw hands. Model returned
  512x512 despite 640x1536 requested (aspect squash). Same failure family as Route A and
  sibling Janae swimwear (black frame / null download). NO retries.

## OWED (never presented as done)
1. TRUE BARE TURNAROUND: bare legs, bare feet, hips/lower torso below the waist — NO bare
   source exists anywhere on disk. Bare assemblies end at the waist cut (front y1015, back y910).
2. Relaxed/home + swimwear outfit sheets (Horde failed both; need a likeness-holding route —
   Gemini reconnect still flagged for parent/owner).
3. BW + DB BACK outfit sheets — no BW/DB back torso pieces exist in the puppet set.
4. GP-overlay redraw pass for the missing skin (torso side fills are flat grey at zoom — honest
   stand-ins, not drawn skin). Neck-side white notches (inherited from puppet set) same queue.
5. T-pose: derived rotation only; small shoulder gap at the pivot; no 3/4 view built.

## RESIDUALS (disclosed honestly)
- Torso side fills: flat grey, no hatch lines — visible at zoom, read as shaded skin at sheet scale.
- Wrist bands: flat skin patch, 2-3px dark chain-knot remnants at silhouette edges (covered by
  the bracelet piece when dressed).
- Neck seam/notches at head/torso junction (inherited from the approved puppet set; its README
  notes the same 2D-layout gap family).
- BW hat top slightly clipped by the sheet title text (cosmetic).
- Back hands: fingers splayed per source art; front hands read clean.
- Vest side panels flap past the torso silhouette at the waist (piece shape, both views).
- DB torso hem is torn/uneven by design; legs+boots sit +55px from native to meet it.
- Memory: 7.9Gi total, ~1.1Gi available at staging — NO Blender runs in this lane (generation/cutting first, per memory note).

## TOOLS (in tools/)
- horde_ozzie_img2img.py (Route A, closed), horde_ozzie_clothed.py (clothed attempts)
- cut_torso.py, fix_back_straps.py, fix_front_straps.py, fix_torso_v2.py, fix_wrist_v3.py
- separate_bracelet.py, fix_bracelet_drape.py, fix_bracelet_drape2.py
- adopt_pieces.py, adopt_form_arms.py, build_assembly.py (+ _v2, _v3), build_outfits.py
- harmony-cutout/ (method tools, 5 files)
