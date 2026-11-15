# CHECKPOINT — Tammy Puppet Rebuild (Grease Pencil Overlay Method)
Lane: _tammy-puppet-rebuild-gp-20261114 | Branch: new version cut001r_v3.blend (NO MERGE)
Status: STARTED 2026-11-14 ~15:37 CT — BACKGROUND lane, does NOT block the episode.
Episode moves on via the generation lane (001R generation, f3173d78). This lane reports
ONLY when the rig is actually good (V3/V4 2D), or stuck with the exact blocker.

## OWNER VERDICT (2026-11-14 ~15:37 CT)
None of the puppet rigs have been good yet. The missing method: Grease Pencil overlays
on confirmed character art were NOT used. Her art — the poster with her character art —
with a GP overlay to place all of her body and everything would have got it right.
Instead time was wasted doing it wrong. The episode moves on in other ways while the rig
is done correctly in the background, because it is not usable for the episode yet.
Related verdicts: v2 idle = V2, left arm scale wrong, not V3/V4 2D enough, NEVER approved
(15:34 CT). v1 mask-cut pieces OWNER-REJECTED 2026-11-11 ("circular and square crops that
don't follow the outlines... not industry standard"). Proof clip (3D base) REJECTED 15:17 CT.

## METHOD (Grease Pencil Overlay Law, owner 2026-11-11)
GP overlays DIRECTLY on top of confirmed art. The overlay IS the accuracy check —
proportions, scale, placement of every body part. No piece placed from memory or by eye.

## CONFIRMED ART (sources of record)
- designs/tammy-figure-fullbody-v1.png (940x2282, owner-approved full-body figure;
  blue hair, black off-shoulder cable-knit sweater dress, tablet LEFT hand, platform boots)
- Settei face = accepted anime likeness (owner 2026-11-11 08:59 CT: "This got her —
  she already looks like anime, likeness perfect."). Settei governs pieces AND face.
  designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg +
  designs/tammy-outfit2-pieces-settei-OWNER-20261111.jpg
- Rig kit (owner-delivered): designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg
  (bald base heads F/3/4/S/B; eyes/brows/phoneme mouths; 3 modular hair systems)
- V4 sheet of record: v1 eyes, v2 nose+lips, v3 body official.
- AI poster pack Tammy art: posters/ai-pack-v1 (merged to main eb8d5d7).
- BIBLE Tammy face spec: very large wide-set dark eyes, heavy winged liner, long lashes,
  thin high-arched brows, igari blush, full glossy nude-brown lips, small black CROSS
  tattoo under one eye, nose piercing, spiked choker + bat-wing heart pendant,
  warm brown skin LOCKED (cheek (168,129,120), thigh (167,130,118)), soft oval face.
- EARRING LAW (HARD): NO earrings anywhere — ears stay BARE.

## EXISTING PIECE SETS (from REDRAW-CHECKPOINT.md, 2026-11-11 PM)
- Painterly set: 38 pcs, joint test pass (LIVE parallel likeness language).
- Clean settei-style O1 set: 25 pcs, 3 gates run.
- O2 set: 14 pcs — torso lace-panel hole fill OWED (blue shows through chest).
- KIT set: 21 pcs — assembly + joint test pass (6/6 joints worst gap 0), bare ears verified.
- Wardrobes 03-panel: 104 extracted comps incl. fragments, ID pass PENDING.
- NEXT STEPS owed from that lane: (1) O2 torso hole fill; (2) kit assembly into Blender
  puppet (THIS LANE); (3) wardrobe ID/naming + registration; (4) TQ view set after FRONT gates.

## NEGATIVE EXAMPLE (do NOT build on, do NOT modify)
- cut001r-v2/cut001r_v2.blend + render-v2/cut001r-tammy-idle-96f.mp4 (V2, left arm
  scale wrong, not V3/V4 2D enough, never approved).

## STEPS
[x] 1. Locate + own-eyes read confirmed art (V4 sheet figure, settei turnaround,
      rig kit sheet, REDRAW-CHECKPOINT.md, PIPELINE-V2-DRAWN.md)
[x] 2. Measure landmarks from confirmed art (LANDMARKS.md — HSV mask + skin mask
      + own-eyes; KIT registration cross-check)
[x] 3a. PIL overlay on source figure — GATED PASS (v3, own-eyes): face oval/eye
      line/neck/shoulders/arms (hanging arm 750px)/torso/legs/boots/tablet/hair
      falls all sit on the art. v2 had the tablet-arm elbow ON the tablet face
      (700,555) crossing the chest — corrected to (600,520)->(645,640) behind
      the tablet. File: work/overlays/overlay_source_figure.png (940x2282).
[ ] 3b. Blender GP overlay + armature skeleton (build_overlay.py, syntax OK) —
      QUEUED behind RAM gap: waiter pid 82158 (wait_overlay.sh, 180-min window,
      log work/wait_overlay.log; check 1: avail 2,070,060KB others=1 — NO GAP
      yet). Blender does NOT run into a pressured machine.
[ ] 4. Build pieces to match overlay exactly (register O1 + KIT pieces onto
      overlay landmarks; fix left arm scale vs overlay; finger bones must bend)
[ ] 5. Assemble cut001r_v3.blend (new file, never overwrite v2), pose 001R idle
[ ] 6. Render idle, own-eyes gate frame by frame (overlay proportions, likeness, arm scale)
[ ] 7. Report ONLY when it clears V3/V4 — else keep working, report still-in-progress w/ gap

## v2 DEFECT — MEASURED (f001 of cut001r-tammy-idle-96f.mp4, 940x2282 canvas)
- Left arm (viewer left): sleeve cap y~550-650 DETACHED (shoulder line y~450-500);
  hand (skin mass) y~850, x 60-138. Arm span ~300px vs ~750px correct = ~40%
  SCALE. Shoulder ~150px too low. Pieces detached with visible gaps.
- Face: WRONG likeness (different face, short bob hair vs long fall). Hair back
  piece misplaced (pink shape behind head). Right arm: flat strap, hand
  oversized/blocky. Legs too thin/long vs source. Blink does NOT evaluate
  (eyes open at f80 — BLINK_NOT_IN_FULL_RENDER per its PROVENANCE.md).
- v2 honesty labels: CUTOUT_PUPPET, SINGLE_ANGLE, TABLET_POSE, MISSING_CLIP,
  SYNTHESIZED_STAND-IN, DERIVED_LIDS, NOT AI_PLATE.

## PIECE SOURCES (located 2026-11-14)
- O1 set (clean settei-style, 25 pcs, 3 gates run): ~/workspace/_deepwire-cut001r-20261111/src/pieces/
  (26 files: boots, eyes, hairback/front, hand_R, headbase, LARM, LARM_FRONT,
  LEG_L/R, mouths, neckchoker, RARM, RARM_FRONT, tablet, torso).
- O2 set (14 pcs): .../src/pieces-o2/ (bag, choker, farms, hair, hands, head,
  legs, pelvis, torso, uarms). O2 torso lace-panel hole fill still owed.
- KIT set (21 pcs, assembly + joint test pass, bare ears verified):
  cut001r-tammy-puppet/pieces-v2/kit/ + pieces-kit/ (registered via build_kit.py:
  S=1.85, paste (185,-30); eyes (324,249)/(510,247); brows (324,192)/(510,190)).
- Painterly set (38 pcs, LIVE parallel language): pieces-v2/gen/ sheets A-G.
- v1 mask-cut pieces/ (tammy-armR_tablet, tammy-armL, tammy-torso...): OWNER-REJECTED,
  DO NOT USE.
- Wardrobes 03-panel: 104 comps incl. fragments, ID pass PENDING — not for v3.

## PIPELINE NOTE (PIPELINE-V2-DRAWN.md, owner 2026-11-11)
Official episode cuts are DRAWN cels (genga/douga), NOT cutout puppets — V1 puppet
stays only for intro/outro/packaging. The v3 puppet's honest place: construction/
posing reference for V2 drawn cels (V2 steps 1-2: pose a toon rig, render line art
as the under-drawing) + intro/outro/packaging. It is NOT the episode cut itself —
the episode goes the V2 drawn / generation route (lane f3173d78).

## LOG
- 15:37 CT: lane started, checkpoint created, puppet CHECKPOINT.md + REDRAW-CHECKPOINT.md read.
- 21:39-21:46 UTC: confirmed art read own-eyes (full-body figure, settei turnaround);
  landmarks measured (HSV + skin masks); v2 defect measured from f001;
  overlay v1/v2/v3 drawn + own-eyes gated (v3 PASS); LANDMARKS.md written;
  build_overlay.py written (syntax OK); wait_overlay.sh written (bash -n OK);
  waiter launched pid 82158 (180-min window). Disk-quota flicker: one overlay
  save failed Errno 122, retry succeeded; frame extraction used /tmp.

## PAUSED — OWNER PAUSE ORDER (2026-11-14 ~19:19 CT)
NO 3D Blender work, NO puppet rigs right now. This lane is PAUSED.
- State: GP overlay v3 built + own-eyes gated PASS; LANDMARKS.md measured; build_overlay.py written (syntax OK). The v3 blend (cut001r_v3.blend) does NOT exist yet — assembly (step 5) was queued behind the RAM gap and never ran (overlay waiter died in the daemon restart, not relaunched). Staged to branch tools/tammy-puppet-gp-v3, NO MERGE.
- O2 torso lace-panel hole fill still owed. v1 mask-cut pieces/ are OWNER-REJECTED, never use.
- Honest place: construction/posing reference for drawn cels + intro/outro/packaging, NOT the episode cut (official episode cuts are drawn cels).
- What's next (on resume, owner call): Blender GP overlay + armature (build_overlay.py) → register O1 + KIT pieces onto overlay landmarks (fix left arm scale) → assemble cut001r_v3.blend → render idle → own-eyes gate frame by frame. Report ONLY when it clears V3/V4.
- How to resume: read this checkpoint + LANDMARKS.md + work/overlays/overlay_source_figure.png; piece sources in ~/workspace/_deepwire-cut001r-20261111/src/pieces/ (O1, 25 pcs) + cut001r-tammy-puppet/pieces-v2/kit/ (KIT, 21 pcs). Branch tools/tammy-puppet-gp-v3, NO MERGE.
