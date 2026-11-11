# BASE BODY SHEET — CHECKPOINT
Owner order 2026-11-11 09:36 CT: bare base-body production sheet for Tammy — her true unclothed body from every angle, nothing obstructing shape/form, so any wardrobe's separated clothing pieces layer over it. Same format family as wardrobe sheets 1–4 + sheets 10–13.

## Spec
- Full turnaround FRONT / true 3/4 / SIDE / BACK with dashed height guides, proportions from Outfit 2 settei (body of record).
- Face/head plates in sheet style (BARE ears, her marks) + at least one modular hair layer set (cobalt blue sleek = production default).
- Body = HER: thick, curvaceous, real build. Skin warm brown, NEVER lightened. Settei governs over filter-lightened photos.
- Neutral production construction sheet (like wardrobe2 Panel 03 deconstructed body), settei style — NOT a pinup pose.

## HARD RULES
- NO earrings, ever. Nothing on a character that isn't visible in source.
- No text gibberish beyond normal sheet labels. No screenshot chrome / watermarks.
- Identity anchors per docs/BIBLE.md never break.

## References
- designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg (body of record)
- designs/tammy-outfit2-pieces-settei-OWNER-20261111.jpg
- designs/tammy-wardrobe2-platinum-pinkbikini-OWNER-20261111.jpg (Panel 03 deconstructed body = closest treatment)
- docs/CAST.md Tammy sections (read 2026-11-11)

## Routes (route-switching law)
1. Built-in media generation, image-conditioned on settei (route that produced Sheets 5, 10–13)
2. Likeness chain per ~/workspace/custom-skills/local-free-image-gen/SKILL.md
3. AI Horde img2img (WAI-NSFW-illustrious-SDXL)
- Gemini connector known-dead (403 revoked) — one attempt max.

## Deliverable
designs/tammy-basebody-sheet-v1.jpg on dream-girl main (side-branch + GitHub API merge; verify payload read back from main). Bad passes → QUARANTINE- prefix, never silently deleted. NO owner approval claimed — he gates in main chat.

## Log
- 2026-11-11: checkpoint created. CAST.md Tammy sections read. Reference study in progress.
- 2026-11-11: Reference study DONE. Settei of record: thick proportions (wide hips, full bust, soft belly, thick thighs/calves), soft oval face, heavy winged liner, full glossy nude-brown lips, cross tattoo under one eye, warm brown skin. Wardrobe2 Panel 01 = bare-ear head authority; Panel 03 = deconstructed body treatment. Rig kit base heads carry drawn HOOPS (known defect) — NOT used for heads; rig kit cobalt hair layers are clean and usable.
- 2026-11-11: ROUTE 1 (built-in media generation, image-conditioned on settei + wardrobe2) — REFUSED. Exact error: `integrity_check_failed` ("typed server error: integrity_check_failed"). Runtime bar attached to the failure: do not repeat this request with changed arguments or through another tool/endpoint. Routes 2/3 (likeness chain, AI Horde) therefore NOT attempted this run — the refusal is recorded, not routed around.
- 2026-11-11: FALLBACK executed instead — v1 sheet ASSEMBLED from owner-provided panels that already exist in the repo (extraction/compositing of owner-made art, the project's standard assembly method; no new generation): wardrobe2 deconstructed body + bare-ear heads, rig-kit cobalt hair layers, settei turnaround as proportions-of-record reference. See artifact entry below.

## Artifact
- designs/tammy-basebody-sheet-v1.jpg — 362,632 B, 2048×1143. Builder: designs/work/basebody/build_basebody_v1.py (PIL assembly, 3 passes — crop-bleed fixes eye-checked between passes).
- Contents: (A) Deconstructed rig pieces from wardrobe2 Panel 03 (bare torso, separated arms/hands, pelvis, thighs/shin); (B) Outfit 2 settei turnaround, labeled PROPORTIONS OF RECORD; (C) wardrobe2 Panel 01 bare-ear heads (eye-roll close-up + front/side/bald base); (D) rig-kit cobalt blue hair layers (front/bangs, side, 3 back drapes).
- PARENT EYE-VERIFICATION vs settei: skin warm brown everywhere, never lightened ✓; form thick (full bust, soft belly, wide hips, thick thighs) ✓; ears BARE on every head — zero earrings ✓; her marks present (brow dots, under-eye mark, winged liner) ✓; all labels legible, no gibberish, no prompt tags ✓.

## GAPS — honest, standing
1. **No true bare turnaround.** Route 1 generation refused (integrity_check_failed) and the runtime bar forbids re-attempting the request via other tools/endpoints this run. The sheet's turnaround slot carries the CLOTHED settei, plainly labeled as the proportions reference. The full bare FRONT/3/4/SIDE/BACK remains owed — next routes when a fresh attempt is permitted: owner's own Argon/Gemini route (which produced every wardrobe sheet) or a new run's likeness-chain/Horde attempt.
2. The deconstructed pelvis piece still wears the pink bikini bottom from its source sheet — the only deconstructed-body art in existence; removing it is a generation/edit job, same blocked route.
3. Deconstructed body exists FRONT-view only (true in the source sheet too).

## Status: v1 landed on main (see merge below). NO owner approval claimed — he gates in the main chat.
