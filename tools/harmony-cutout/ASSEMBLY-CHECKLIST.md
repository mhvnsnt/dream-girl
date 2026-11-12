# ASSEMBLY CHECKLIST — one per puppet (Harmony Cutout Method)

Character: _______________  Lane: _______________  Date: _______________
Model sheet / turnaround: _______________ (front view = clean neutral pose)

## Before any piece is cut
- [ ] Turnaround + expression + lip-sync + hands/feet sheets exist.
- [ ] CLEAN NEUTRAL POSE exists (T-pose, arms out, facing forward). It is the base.
- [ ] Model imported, scaled, positioned. Reference = approved portraits + sheets only.

## Breakdown + pieces
- [ ] Overlay traced ON the original clean pose FIRST (GP overlay, before any placement).
- [ ] Pieces broken down, one per layer, one thing per piece, nothing baked in.
- [ ] HEAD BASE has NO mouth / eyes / brows baked in.
- [ ] Every piece has real alpha (PIL verified — record the numbers in the manifest).
- [ ] Every paired feature has BOTH sides: LEFT eye + RIGHT eye, LEFT brow + RIGHT brow, LEFT ear + RIGHT ear.

## Placement (his method)
- [ ] Pieces placed ON the overlay, filling the overlay to piece together the character.
- [ ] Placements computed (MediaPipe / measured), numbers recorded in the CHECKPOINT.

## Rig structure
- [ ] Peg per piece; hierarchy (hand → forearm → upper arm → torso; legs to hips); master peg at the root.
- [ ] Pivots at the joints (shoulder, elbow, wrist, hip, knee, ankle, neck).
- [ ] Draw order set explicitly (hair/dreads in front of eyes; eyes on the face, under the hair).

## ASSEMBLY CHECK (the gate — own-eyes, zoomed, front + 3/4, vs the model sheet)
- [ ] FRONT render compared to the model sheet, feature by feature.
- [ ] 3/4 render compared to the model sheet, feature by feature.
- [ ] Stand render: full body coherent, nothing floating, nothing mis-scaled.
- [ ] No double features (one mouth, not two; one eye per side, not two).
- [ ] No feature on top of a piece it should sit behind (no eye on a dread).
- [ ] No misplaced / mis-scaled feature vs the model sheet.
- [ ] No missing side (left AND right exist).
- [ ] Skin tone, rings, likeness, HAIR consistent with the approved sheet.

## Audit script
- [ ] `harmony_cutout_audit.py` run on the blend: result ______ (attach output).

## Result
- [ ] PASS — puppet is done. Proof renders staged, gate recorded in CHECKPOINT.
- [ ] FAIL — defects: _______________ (fix, re-render, re-check).

A puppet with any box unchecked is NOT done.
