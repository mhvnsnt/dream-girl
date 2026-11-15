# GATE REPORT — Tammy base fix, STEP 1 (anatomy reshape v3)

**Lane:** Tammy base-fix V5/V6, workdir `~/workspace/_tammy-base-fix-v5-20261114/`
**Branch:** `tools/blender-quality-bar` (NO MERGE)
**Gate date:** 2026-11-14 ~18:30 CT
**Artifacts gated:** `work/renders/before_after_step1.png` (contact sheet, 10 panels) + 10 full-res stills (front, 3/4, face_front, face_34, hand_R — before/after each) + `work/tammy_v5_fix_v3.blend`
**Blend:** `tammy_v5_fix_v3.blend`, 8,293,873 B, sha256 `3657c80e4a63e58240c49cde3438a771300910f4b1b0cab90f53d1ce6e7f2930`
**Pristine base:** sha256 `aa77ffbf12233a14563fe107e7ef228525098385ed5ef94bc597d6677104f0f5` — untouched, verified.

## VERDICT: FAIL (not yet)

The torso is fixed. The shoulders, arms, and neck are not. The dressed silhouette does **not yet** read as an anime chick. One more reshape pass (v4) is needed — on shoulders/arms/neck only. The keeps are all held, and the waist/hip/bust fix must not be redone.

The owner's "weird fat old lady" read is **reduced but not gone** — the sloping shoulders + tube arms + column neck still carry it.

## Per-check results (own-eyes, full-res stills)

| # | Check | Result | Evidence |
|---|-------|--------|----------|
| 1 | Waist / hip / bust definition | **PASS** | Dress now has a visible bust → waist → hip curve (front + 3/4). Dress waist 0.473 vs bust 0.595 / hip 0.598. The tube read is gone from the torso. |
| 2 | Deltoid cap | **FAIL** | Shoulders still slope from the neck at ~45°. No horizontal shoulder line rounding down into a cap. Shoulder lift (391 body verts + 3 dress verts) did not produce a visible cap at the silhouette. |
| 3 | Arm taper | **PARTIAL** | Slight forearm taper visible (hand_R row), but the arms still read as uniform tubes. No elbow definition. Upper arm unchanged in read. |
| 4 | Neck / trapezius detail | **FAIL** | Neck still a thick column. No trapezius slope. Jaw-to-neck transition still a blob. Trapezius narrowing (166 verts) is not visibly distinct. |
| 5 | Legs kept | **PASS** | Calf 0.326 unchanged; visually identical. |
| 6 | Hands kept / unmoved | **PASS** | Verified EXACT: z=0.80 w=1.199, z=0.85 w=1.152 (`check_hands_v3b.log`). Visually identical in the hand_R pair. |
| 7 | Blush kept | **PASS** | Unchanged, still good. |
| 8 | Head shape kept | **PASS** | Unchanged. |
| 9 | Face, Step 1 scope only (nose / jaw) | **PARTIAL** | Nose slightly wider/rounder (1,167 verts), jaw slightly softer (106 verts). Eyes and mouth unchanged — correctly; they are Step 3 scope and still V2. |

## What v4 must do (specific)

- **Deltoid cap:** the shoulder line must flow horizontal from the neck, then round down into a cap. Kumo/2AM construction: neck + shoulders + chest as ONE continuous surface. The v3 shoulder lift was too weak / wrong direction — it lifted verts but did not change the slope angle. Target: a visible horizontal shoulder segment before the deltoid rounds down.
- **Arms:** stronger taper (deltoid → elbow → wrist) + explicit elbow definition. The v3 chain radial scaling moved verts (1,960 body verts) but the visual read barely changed — the scaling factors need to be stronger, or the elbow needs a dedicated shaping step.
- **Neck / trap:** trapezius slope from the jaw to the shoulder + a jaw-to-neck transition that reads as a neck, not a blob. Build neck + shoulders + chest as one surface (2AM Stage 3 grammar).

## What v4 must NOT redo

- The waist/hip/bust (it passes — do not touch the dress torso shaping).
- The hands (unmoved, keep), the legs, the blush, the head shape.

## Measurements (reshape v3 run log)

- Body: bust 0.598 / hip 0.511 / shoulder 0.499 / calf 0.326 UNCHANGED / face 0.246 UNCHANGED.
- Dress: bust 0.595 / waist 0.473 / hip 0.598 / shoulder 0.496.
- Body waist torso-only EMPTY by design (body mesh has no mid-torso section z~0.85–1.02 — pre-existing cage defect; the dress carries the waist).
- Chain radial 1,960 verts scaled, 3,358 finger/palm skipped; z-band 1,818 shaped, 3,192 hand skipped; dress 1,180 scaled, 4,107 torso shaped; nose 1,167; jaw/chin 106; shoulder lift 391; trapezius 166.

## Notes

- The face features (eyes, nose, mouth) are Step 3 scope. The nose got a small Step 1 improvement; the eyes (lid line still high, white above iris) and mouth (flat painted slit) are still V2 and still fail — that is expected and is not part of this gate.
- The waiter pipeline (rebuild → hands verify → copy to work/ → 2 missing before-stills → 5 after-stills → contact sheet) ran clean end to end: ALL DONE 23:07:50 CT. One OOM kill on the first before-stills attempt (rc=137) was recovered by the relaunch.
- Steps 2–4 are NOT started. The owner calls the next step after seeing this gate.
