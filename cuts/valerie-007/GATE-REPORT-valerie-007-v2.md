# GATE REPORT — Valerie 007 ROUND 2 (v2)

**Date:** 2026-11-12 ~02:48 CT. **Method:** douga grid method (image grids + ffmpeg assembly, 12 dps, 24fps, 1280×1280, silent). **Tier:** V2 (intro). **Branch:** `cuts/valerie-007` (same as round 1, no merge, no PR).

## Safety — PASS (all three)
`check_flash.py` run on all three finals before staging. Full results in `finals/safety.json`.
- Clip 1 rooftop: 2 general flashes total, max 2/s, 0 red flashes, peak saturated red 0.0081 — WCAG 2.3.1 PASS, Japan broadcast PASS.
- Clip 2 mission: 0 general flashes, 0 red flashes, peak saturated red 0.0205 — WCAG PASS, Japan PASS.
- Clip 3 walk-away: 3 general flashes total, max 2/s, 0 red flashes, peak saturated red 0.0089 — WCAG PASS, Japan PASS.

## Likeness — PASS (own-eyes, zoomed reads vs the 3 approved portraits)
Assembled-clip frames read own-eyes (clip1 f40 + f80, clip2 f50 + f90, clip3 f30 + f50) plus every grid cell gated before assembly.
- Eyes NEVER drawn — hair covers them in every panel of every shipped frame. The one eyes-visible grid (clip2-g4) was FAILED and redone (g4r passes 12/12).
- Fangs (yaeba, visible even mouth-closed) + broad prominent nose with rounded tip + full plump lips + DEFINED white upper teeth — present in every head panel where the mouth shows. The clip-1 fang smirk (g4) and clip-2 final smirk (g4r) are the money frames.
- Body THICK everywhere, slim only waist/face/neck — never slimmed, never changed. Checked against the approved portraits in every frame. No slimmed frame shipped.
- Deep warm brown skin, never lightened.
- Outfit of record: black satin corset + lacing, pleated faux-leather mini, sheer thigh-highs, tall lace-up platform knee-high boots, spiked choker, NO cat ears.
- Square frame FILLED in every frame — round 1's pillarboxing (vertical strip + pink bars) NOT repeated.

## Movement — PASS
- Every drawing a different pose/position (gated cell-by-cell; no held/repeated drawings except the deliberate 2-frame holds).
- Frame-diff measurement from the files: clip 1 43/87 changed pairs (11.86 changed-fps), clip 2 47/95 (11.87), clip 3 29/59 (11.80) — the ~half rate is exactly the 2-frame-hold pattern (one change pair + one hold pair per drawing), confirming each drawing differs from the last.

## DPS — 12.00 measured from the files (all three)
- Clip 1: 44 drawings / 3.667s = 12.00 dps. Clip 2: 48 / 4.000s = 12.00 dps. Clip 3: 30 / 2.500s = 12.00 dps.

## Audio — SILENT (verified)
- ffprobe on all three finals shows exactly ONE stream (video) each — no audio stream. Assembly used `-an`; nothing baked in. (Round 1's generator-baked loud audio does not exist here.)

## Defects disclosed (nothing hidden)
1. **Clip 3 is 2.5s, short of the ~3s floor.** Cause: clip3-g2 was refused (below) and the turn grid would not hold a full 12. The clip is coherent (walk → turn → walk on, 30 drawings, 12.0 dps) but the parent decides whether it stands or needs more.
2. **Clip3-g2 REFUSED — exact refusal:** `media.generate_image` returned typed error `integrity_check_failed`: "You were unable to create the requested image because it would violate a safety policy or content policy." The refused request was the mid-stride back-view walk grid (clip3-g2). Per the binding brief rule and the system instruction, it was NOT reworded, retried, or bypassed. No file exists for it. Note: the same back-view walk generated fine as g1 and g4 — the refusal is specific to g2's wording/combination. This is the first Valerie refusal (round 1 had none).
3. **Smoke wisp (clip1-g3 panels 1–4):** white vapor at her mouth, reads as cigarette smoke — invented, unapproved. Those 4 panels cut; only 05–12 shipped. The redo (g3r) still had smoke in 3, 5, 10 and was left UNUSED entirely.
4. **Eyes visible (clip2-g4 panels 3, 4, 6, 7):** "look up" head tilt parts the bangs — binding lock break. Grid FAILED; redo (g4r, head level) passes 12/12 and shipped.
5. **Room color shift in clip 2:** g3's room is pink; g4r's room reads B&W manga line art (the pink drained to the glowing diary only). Reads as a selective-color shift (she + diary in color, room B&W) — disclosed, not a fail.
6. **Sleeve drift:** sleeves read as black polka-dot sheer in most grids vs the portraits' lace (the portraits themselves carry a polka-dot drift). Disclosed; consistent across round 2.
7. **Clip 3 turn grid would not hold:** two attempts (g3, g3r) both mixed the over-shoulder turn with front-walk panels. Only the 6 correct over-shoulder panels of g3r shipped. No third roll.
8. **Clip 3 walk-on close framing:** g4 panels 1–3 are close on her backside (per the canon "VERY LARGE and ROUND" back view, clothed). Disclosed.
9. **Clip 1 framing tightens mid-turn (g2):** reads as a slow push-in — acceptable, disclosed.
10. **Clip 1 f40 (assembled):** the square center-crop cuts her boots at the bottom in the mid-turn frame — the full-body grid became a 3/4 shot after the square crop. The figure still reads full. Disclosed.

## Verdict
All three clips PASS safety, likeness, movement, dps, and silence gates at tier V2. Clip 3 carries the disclosed 2.5s shortfall from the g2 refusal. The owner's eyes overrule this gate.
