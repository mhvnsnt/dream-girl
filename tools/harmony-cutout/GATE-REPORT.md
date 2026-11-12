# HARMONY CUTOUT METHOD — GATE REPORT (wire-up lane, 12:12–12:2x CT Nov 12)

## What was built
- Method doc: `docs/production/HARMONY-CUTOUT-METHOD.md` (10 steps, his method is the placement step, Harmony hierarchy/pivots/draw order/assembly check around it).
- Setup script: `tools/harmony-cutout/harmony_cutout_setup.py` (scaffold builder — model plane, GP overlay + frame guides, master peg, 17-bone T-pose armature, 20 empty piece planes).
- Audit script: `tools/harmony-cutout/harmony_cutout_audit.py` (the gate — 9 automatic checks A1–A9 + 4 manual checks M1–M4).
- Templates: `tools/harmony-cutout/PIECE-MANIFEST.json`, `tools/harmony-cutout/ASSEMBLY-CHECKLIST.md`.
- Proof scaffold: `tools/harmony-cutout/quezada_cutout_scaffold.blend` (built by the setup script from the Quezada sheet).

## Setup script test — PASS
Ran headless (Blender 5.2.4, xvfb-run):
- GP_OVERLAY_QUEZADA: empty overlay layer ready (trace the clean pose here).
- GP_FRAME_GUIDES_QUEZADA: 13 strokes (center cross, frame border, safe area 90%, field guides 10F/8F/6F, perspective rays).
- MODEL plane: Quezada sheet 1920x1280 loaded, aspect 1.500.
- RIG_QUEZADA: 17 bones, T-pose hierarchy, parented to MASTER_PEG_QUEZADA.
- Piece planes: 20 created (no images — the lane loads pieces onto them).
- Saved: quezada_cutout_scaffold.blend (99,035 B).
- Two bugs found and fixed during the test: engine enum is BLENDER_EEVEE (not BLENDER_EEVEE_NEXT) on this build; `add_lines` referenced an undefined `name` (fixed to gp.name/layer_name).
- Known limitation (documented, not a failure): `mat.grease_pencil.color` is None on a fresh material in this Blender build even after assignment — the GP material color cannot be set by script here. The overlay strokes still exist as data and the lane can assign a color in the UI. (The v10 lane worked around this by reusing an existing GP material.)

## Audit script test — v10 puppet (the worked example)
Ran the audit against `DG_QUEZADA_PUPPET_v10.blend` (the PR #86 blend). Result: **AUDIT FAIL — 11/17 automatic checks passed.** The audit catches exactly the defects the owner found, plus one more.

### PASS (11)
- A1: GP overlay objects: ['GP_OVERLAY_V10']
- A2: GP frame-guide objects: ['GP_FRAME_GUIDES']
- A4: Armature RIG, 37 bones, all roles present (pelvis/hips, spine, neck, head, upper-arm, forearm, hand, thigh, shin, foot, L+R)
- A5-FRONT-EYE / BROW / EAR: L=YES, R=YES
- A6: 90 piece planes, all have an image (WGT_* widgets excluded)
- A7: no opaque or unloaded images; 57 semi-transparent warnings (older pieces carry anti-aliased edges — reported, not a fail; the PIL file-level check is authoritative for binary alpha)
- A9-BACK / FRONT / TQ: one mouth visible per view (FRONT_MOUTH_REST only)

### FAIL (6) — all real defects
- **A3: Master peg: NONE FOUND.** The v10 blend has no master peg. Genuine method gap — the fix lane must add one.
- **A5-TQ-EYE: L=NO, R=NO (a single un-sided piece is NOT a pair).** The TQ view has only TQ_EYES_OPEN (one wide piece) — no separate left and right eye. This is the owner's "only a left eye" defect.
- **A5-TQ-BROW: L=NO, R=NO.** TQ brow is a single un-sided piece.
- **A5-TQ-EAR: L=NO, R=NO.** TQ ear is a single un-sided piece.
- **A8-FRONT: front hair/dreads Z=-0.0450, eyes Z=-0.0500 — EYES IN FRONT OF HAIR (eye-on-dread).** Confirmed numerically: the eyes sit 0.005 in front of the hair in the FRONT view.
- **A8-TQ: same — eyes Z=-0.0500, hair Z=-0.0450 (eye-on-dread).** Same defect in the TQ view.

### Audit bugs found and fixed during this test
1. Blender 5.2 object type for grease pencil is `GREASEPENCIL`, not `GPENCIL` (A1/A2 first run found none).
2. A5 keyword matching: single letters "L"/"R" matched inside words ("HALF" faked an L, "BROW"/"EAR" faked an R). Fixed to whole-token matching (split on '_').
3. A5/A8 ran on BACK too — BACK legitimately has no face features. Now FRONT/TQ only.
4. A6 counted WGT_* bone-widget objects as pieces. Excluded.
5. A7 first run read 0x0 images — the audit copied the blend to /tmp, breaking relative image paths (//pieces/...). Now copies to the same directory (".audit-copy.blend") and deletes it after.
6. A8 first run compared loc.Y (vertical in this blend) instead of loc.Z (depth). Depth is Z; more negative Z = in front.
7. A9 first run counted expression variants as duplicates. Now counts only VISIBLE mouth pieces per view.

## Manual checks (M1–M4) — not auto-verifiable, the lane verifies own-eyes
- M1: HEAD BASE has no mouth / eyes / brows baked in (one mouth, not two).
- M2: Assembled puppet matches the model sheet, feature by feature, front + 3/4.
- M3: Pivots sit at the joints.
- M4: Overlay was traced on the clean pose FIRST, before placement.

## Coordination
- The Quezada fix lane (9a363912, sibling) is applying this method to the v10 puppet. The framing correction (his method is complete and is the placement step; Harmony builds on it, does not replace it) could NOT be sent to it directly — it is a sibling, not a child of this lane (`subagent.send` returned "outside scope 'direct'"). The parent must relay it. Recorded in CHECKPOINT.md.
- The fix lane's checkpoint has no section for its work yet (checked 12:1x CT — 258 lines, last section is the turnaround lane + 12:06 CT diagnosis).
