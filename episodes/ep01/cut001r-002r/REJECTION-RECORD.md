# REJECTION RECORD — CUT 001R episode pipeline
Lane: 001R Tammy generation | 2026-11-14
Rule: files stay on disk as records. They are OUT of the episode pipeline. NOT deleted. No lane slips them in again.

## REJECTED / UNAPPROVED — do not use in the episode
1. **cut001r-v2 puppet idle (48 drawings, 96f)**
   - Paths: ~/workspace/dream-girl/episodes/ep01/cut001r-tammy-puppet/cut001r-v2/cut001r_v2.blend, render-v2/cut001r-tammy-idle-96f.mp4, render-v2/contact-sheet-48.png, cut001r-v2/contact-sheet-48.png
   - Why (owner 2026-11-14 ~15:34 CT, his words): movement is "pretty decent V2" but NOT really good; he NEVER approved that rig to be in the episode; the scale of the arm on the left is WRONG; "you got everything wrong in this"; NOT really V3/V4 2D enough. Same problem as the other Blender stuff — never reached approval/satisfaction.
   - Status: OUT. A separate puppet-fix lane exists (~/workspace/_tammy-puppet-fix-v3-20261114/) but per the owner order 15:36 CT the puppet is NOT the path into the episode — the GENERATED scene is.
2. **Blender proof clip (Tammy 3D base)**
   - Path: ~/workspace/_blender-quality-bar-proof-20261114/proof_clip.mp4 (3.5s @48fps, 960x540)
   - Why (owner 2026-11-14 ~15:17–15:18 CT, his words): hands and fingers aren't rigged, all too stiff — fingers didn't fold or bend on the point; face is a V2 face, need at least V6; anatomy not fixed — arms shaped weird, body shaped weird, "shaped like a weird fat old lady", not an anime chick; neck shaped weird, shoulders shaped weird; eyes/nose/mouth not good (blush kind of good, legs kind of fine, hands fine in shape only).
   - Status: OUT. The Tammy base fix lane (~/workspace/_tammy-base-fix-v5-20261114/) works the 3D base as BUILD work only — it is not episode material.
3. **3D Tammy rig as an episode asset (tammy_rig_v4_fix.blend, sha aa77ffbf)**
   - Why: BUILD ≠ USE gate (owner 2026-11-14 ~15:04 CT). Approval to BUILD a 3D asset is NOT approval to USE it in an episode. The rig's anatomy reads wrong to him (see #2). Build-only until he explicitly approves a specific use.
   - Status: OUT of the episode. Build work continues separately.
4. **cut001-tammy-weight-shift draft v1 (72 drawings, 6s)**
   - Path: ~/workspace/dream-girl/episodes/ep01/cut001-tammy-weight-shift/
   - Why: SUPERSEDED by the storyboard itself (storyboard §2): "one painted figure bent as a single piece on a flat pink card, no scene, no 16:9 layout, no separate limb pieces, no multiplane" — superseded by this cut and not built on.
   - Status: OUT.
5. **Satsuei v1 proof (satsuei_stack_proof.png)**
   - Path: tools/studio/satsuei/satsuei_stack_proof_v1_WRONG.png (renamed, kept as the wrong example)
   - Why (owner 2026-11-14 ~15:01–15:02 CT): the arm and the book FLOATING; even cut out there is nowhere to place that key in that room background; not the right angle; not professional/industry-standard direction. Do not cut 2D keys out to paste onto 3D backgrounds — the 2D key IS the shot.
   - Status: OUT. Kept on file as the wrong example only. Satsuei is post-production and has not been reached.

## APPROVED / IN-USE for 001R
- Storyboard §2 CUT 001R (storyboard-e-konte-v1.md lines 509-640) — the spec.
- Tammy V4 sheet + settei (designs/media-generation-tammy-character-sheet-v4-*.webp, designs/tammy-outfit2-*-settei-OWNER-20261111.jpg) — likeness reference.
- Room plate BG v002 (EP01_001R_BG_v002.png) — background, owner deciding old vs upgraded v003.
- Transition drawings TR-001..TR-132 + G2 rebuild (commit 3d885bf) — the transition into CUT 101, already owner-approved for G2.
- This lane's GENERATED 001R drawings (pre-production pack + genga + douga) — the episode path.
