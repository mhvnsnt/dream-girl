# CHECKPOINT — Quezada Rig Rebuild (Grease Pencil Overlay Method)
## Lane: _quezada-rig-rebuild-gp-20261114 | BACKGROUND — does not block the episode
## Started: 2026-11-14 ~15:39 CT | Branch: none (new version staged, NO MERGE)

## STATUS
- [x] Lane spawned by parent (owner verdict 15:38 CT)
- [ ] Workdir created (BLOCKED: disk quota — mkdir/touch failing "Disk quota exceeded" despite df showing 28G avail; retrying. Checkpoint held here until the dir lands.)
- [ ] Step 1 STUDY: CAST.md spec, real photos, AMV v3 approved look, s09 rig (negative), Huhhhhm/Fin rig reference
- [ ] Step 2 GP OVERLAYS on confirmed art + real photos (overlays saved, documented)
- [ ] Step 3 ACTUAL PIECES (never pre-posed; posed-arm defect check)
- [ ] Step 4 BUILD rig in Blender/Grease Pencil to match overlay exactly
- [ ] Step 5 RENDER idle/point + own-eyes frame-by-frame gate
- [ ] Step 6 Report ONLY when it clears V3/V4 (or stuck report with exact blocker)

## OWNER VERDICT (2026-11-14 ~15:38 CT)
- GP overlays were NOT used for Quezada either. His Blender rigging is wrong: when he is given a moving arm, the POSED arm is kept there — the static posed arm stays in place while the moving arm moves. That is why he told me to stop using pre-posed pieces and use ACTUAL pieces.
- I have not tried to use Blender right or how he asked, with 2D or 3D stuff. None of it has been approved for the episode yet even after two days of work, because I am not doing it how he asked — with the videos, with all the provided tools, with all the provided resources and source data and information I am supposed to be learning from, researching, and watching.

## BINDING RULES
- ACTUAL PIECES ONLY. No pre-posed pieces anywhere.
- POSED-ARM DEFECT: when the arm moves, the moving arm REPLACES the posed arm — the static posed arm is never left in place alongside the moving arm, and no static arm is ever visible while the arm moves. Verify in every pose and in the rendered idle.
- GP OVERLAY IS THE ACCURACY CHECK: no rig piece placed from memory or by eye alone.
- LIKENESS LOCK (CAST.md): LIGHT-SKINNED, pale, NEVER darker brown; bleached/faded dread tips canon; septum ring always; branch/twig mark under one eye; full neck tattoo, eye symbol at throat; finger letters exist, never invent.
- DELIVERY RULE: do not report to the owner until the rig is actually good (V3/V4). Background lane — episode moves on via generation lanes.

## NEXT STEP
Create workdir + this checkpoint on disk (quota permitting), then read CAST.md Quezada spec + locate real photos + AMV v3 + s09 rig.

## STUDY — COMPLETE (re-persisted 2026-11-14 ~19:25 CT by the pause-and-stage lane)
The original study file (/tmp/quezada-rig-rebuild-study.md, 7,186 bytes) was WIPED in the ~15:52 CT runtime restart. This section re-persists its full substance from ~/memory/2026-11-14.md + the lane handoff, so the study is never lost again. All from sources, nothing guessed.
- SOURCES READ: CAST.md spec; real photos in cast-refs/ at repo root (CAST.md's docs/cast-refs/ path is WRONG); official sheet quezada-sheet-v1.webp (front pointing pose + head study + profile; AGE 24, HEIGHT 182CM, dreads dark brown thick beaded with metal rings, septum hoop + left nostril stud, cheek crack, full neck occult/geometric, finger symbols, eye-print tee, strapped cargo pants, platform boots, NIGI blue calm/protection + ARA red-pink intense/rage); s09 checkpoint + renders; puppet README + v9 stand; BLENDER-QUALITY-BAR.md; AMV v3-work.
- MEDIAPIPE S01 NUMBERS (from his real photos): eye line 0.273, nose tip 0.523, mouth 0.707; torso 35.5% of body height, legs ~53-55%, arm_len/torso 0.853, thigh/shin 0.945.
- POSED-ARM DEFECT CONFIRMED (own-eyes, with mechanism): the FRONT TORSO piece (DG_QUEZADA_FRONT_TORSO.png) CONTAINS BAKED-IN ARMS — full left arm (pale, tattooed forearm, wristband, hand) hangs down the piece + right shoulder/sleeve edge. Separate ARM pieces sit exactly over the baked-in arms in STAND (that is how reassembly IoU 0.9405 is achieved). When an arm moves (pose_wave_f10.png), the separate arm rotates away and the torso's baked-in arm STAYS — wave shows the raised waving arm AND the dark hanging baked-in arm at the shoulder; two arms on each side. Exactly the owner's verdict. FIX (binding): torso re-cut WITHOUT arms (tee + pants only), arms as actual separate pieces; verify in every pose no static arm is visible while an arm moves.
- PUPPET v9 STATE: good (FRONT+TQ+BACK, eye swap proven v8, mouth-box fix proven v9, IoUs 0.9405/0.9566/0.9642, joint test worst gap 0px, relative paths). Wrong: posed-arm defect; TQ dreads tied in a topknot (anchor: dreads ALWAYS hang over the eyes — fix); BACK torso 1px grey hairline seams; EEVEE/AgX wash (face reads grey-white, not warm pale); FV+L phonemes dip below lip line; brows/ears/neck static planes.
- s09 RIG (quezada_s09_rig.blend): OWNER-REJECTED (brown crash-test dummy — a gate that passes on mechanics while the look is a dummy is not a pass; rebuild gates on the LOOK first).
- BLOCKERS AT STUDY END: disk quota wall up for ALL writes (~15:45 CT); RAM 1,050MB avail, 3 Blenders running — no gap. GP overlay build waits for a gap. NEXT: GP overlays in Blender on sheet v1 + real photos, new torso (arms inpainted out) + actual arm pieces cut to overlay, rebuild as v10, render stand/wave/akimbo/point + own-eyes gate. Delivery rule: nothing to owner until it actually clears V3/V4.
- CHECKPOINT-LAW GAP (recorded): the checkpoint was never updated with the study while the lane ran — the study lived only in /tmp until it was wiped. This re-persist closes that gap.

## PAUSED — OWNER PAUSE ORDER (2026-11-14 ~19:19 CT)
NO 3D Blender work, NO rigs, NO puppet rigs right now. This lane is PAUSED.
- State: study complete (above, re-persisted). Build never ran (gated on RAM + quota). Staged to branch tools/quezada-rig-rebuild-gp, NO MERGE.
- What's next (on resume, owner call): GP overlays in Blender on sheet v1 + real photos → new torso (arms inpainted out) + actual arm pieces cut to overlay → rebuild as v10 → render stand/wave/akimbo/point → own-eyes gate. Nothing to owner until it clears V3/V4.
- How to resume: read this checkpoint (study above) + CAST.md Quezada spec + real photos in cast-refs/ at repo root. Branch tools/quezada-rig-rebuild-gp, NO MERGE.
