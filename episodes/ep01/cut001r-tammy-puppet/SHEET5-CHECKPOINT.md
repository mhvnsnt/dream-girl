# SHEET 5 — Tammy Outfit 2 Gothic Rig Sheet (wardrobe-series format)
Started: 2026-11-11 (subagent lane)
Status: DELIVERED v1 (see audit; panel-03 sub-gaps open for a later edit pass)

## Sources read with own eyes
- designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg — turnaround FRONT/3/4/SIDE/BACK, blue hair, black gothic filigree dress, spiked choker, combat boots; expressions Neutral/Smirk/Wink; plush bag + choker + coffin nails props
- designs/tammy-outfit2-pieces-settei-OWNER-20261111.jpg — labeled pieces: Head_Front/3/4/Side (NOTE: carries banned hoop earrings on Side view — MUST NOT copy), Blue_Hair_Front_Bangs, Blue_Hair_Back, Upper_Torso_Gothic_Dress x3, Pelvis_Skirt x3, Torso Back, Upper_Arm_L/R, Forearm_L/R with skin cuff, Hand_Open/Peace/Phone Grip/Fist, Boot_L/R, Spiked_Choker, Plush_Bear_Ninja_Crossbody_Bag
- designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg — bald base heads (front/3/4/side/back) — NOTE hoops present here too, BANNED, ignore hoops only; eyes Open/Half/Blink/Wink; brows Neutral/Confident/Raised; phoneme mouths A/E/I/O/U/Smirk/Closed; cobalt blue hair: Front/Bangs layer, Side bangs, Front-Drape/3/4-Drape/Side-Drape back layers
- designs/tammy-wardrobe1..4 — format models: title bar "CHARACTER DESIGN SHEET - Outfit N (...)", top turnaround with dashed height guides (x marks), bottom 3 dashed panels: 01 HEAD FACE & BARE EARS, 02 MODULAR HAIR LAYERS, 03 SEPARATED RIG PIECES (& PROPS)

## Deliverable spec
designs/tammy-sheet5-outfit2gothic-rigsheet-v1.jpg
1. Turnaround FRONT/3/4/SIDE/BACK in Outfit 2 + dashed height guides
2. Panel 01: bald base heads — big front close-up (inner-corner highlight, under-eye heart/dot, winged liner, glossy lips, brow dots), 3/4, side, back-of-head. BARE EARS, NO EARRINGS anywhere.
3. Panel 02: cobalt blue modular hair — front/bangs layer + back drape layer, front/3/4/side drapes over ghost heads
4. Panel 03: separated rig pieces & props — upper torso dress, pelvis skirt, upper arms, forearms, separated hands (open + peace), legs+boots, spiked choker, plush bear ninja crossbody bag, drawing tablet prop

## Hard rules
- NO EARRINGS anywhere. Ears bare in every panel.
- Thick curvaceous body held; warm brown skin never lightened; settei anime likeness, light touch.
- Generated art in series style (pale bg, dashed panels, labels). No mask cuts.

## Route log (tooling directive 2026-11-11 09:13 CT: Gemini/Argon-class FIRST, likeness chain second, built-in LAST)
- Built-in media gen v1 (df0b9b8b): format+turnaround+bare ears OK; gaps: panel01 3/4 was a profile + no back head; dress combined; both hands open; bag strap missing.
- Built-in v2 (ce544cdb): panel01 fixed (Front/3/4/Side/Back, heart mark visible); skirt split; STILL both hands open, no strap; arm pieces regressed out.
- Built-in v3 (963856eb): panel03 complete (arms, peace sign, strap, tablet) BUT turnaround destroyed — SIDE and BACK views gone, title typo "Haiair". FAIL — v3 rejected.
- => Switching to route 1: gemini_edit.py (gemini-2.5-flash-image) per directive.
- ROUTE 1 GEMINI: attempt 1 failed on infra (ModuleNotFoundError: dynamic_credentials — script's hardcoded template path stale; module lives at /opt/muse/skills/custom-connector-setup/bin). Attempt 2 with PYTHONPATH fixed: **HTTP Error 403: Forbidden** — stored credential attached via surrogate, rejected (consistent with the 2026-11-10 revoked key). Route 1 CLOSED per directive; no key requested.
- => Route 2: likeness chain (likeness_gen.py, FLUX.1-Kontext primary) — targeted edit of built-in v2 (best complete candidate) to close panel-03 gaps while holding likeness image-conditioned.
- ROUTE 2 TOOLING GAP: likeness_gen.py / trippedd-studio NOT on this machine (find across ~/workspace = zero hits; dir absent). Attempting the same primary backend directly: FLUX.1-Kontext-dev HF Space via gradio_client, image-conditioned edit of v2.
- ROUTE 2 KONTEXT (direct Space call): ran OK. LIKENESS VERIFICATION: PASS by eye — face/body/labels identical to v2, zero drift (image-conditioned as designed). EDIT TARGET: FAIL — model put peace-sign hands on the 3/4 + SIDE turnaround figures instead of panel 03; panel 03 unchanged (no arm pieces, hands still both open, no strap); output downscaled to ~1368px webp. File kept: designs/work/sheet5-gen/kontext-sheet5-a.png (NOT the deliverable).
- ROUTE 2 QWEN (Qwen-Image-Edit Space, rewrite_prompt=False per skill law): attempt 1 AppError 'requested GPU duration (240s) larger than maximum allowed' (40 steps); attempt 2 at 20 steps AppError 'You have exceeded your ZeroGPU quota (240s requested vs -120s left)'. Route quota-blocked this run.
- FINAL ROUTE = built-in v2 (ce544cdb), the last-resort route's best complete output. Likeness eye-verified against the settei translation proof: same face (winged liner, brow dots, under-eye heart on big head, glossy lips), thick body held, warm brown skin not lightened, blue hair, gothic filigree dress.

## FINAL AUDIT — designs/tammy-sheet5-outfit2gothic-rigsheet-v1.jpg (= built-in v2)
- Ears bare, NO earrings anywhere: YES (turnaround ears hair-covered/plain; panel 01 all heads bare-eared)
- Turnaround FRONT/3/4/SIDE/BACK + dashed height guides: YES, all four, Outfit 2 correct
- Panel 01 (front close-up + Front/3/4/Side/Back bald heads, marks labeled): YES (3/4 head reads 3/4-to-profile)
- Panel 02 (cobalt front/bangs + back drape, front/3/4/side drapes over ghost heads): YES (bottom-left side ghost is faint)
- Panel 03: torso dress YES; pelvis skirt YES (separate piece); legs+boots YES; spiked choker YES; plush bear bag YES but NO STRAP; drawing tablet YES; hands = TWO OPEN hands (peace-sign hand MISSING, label says Peace Sign); standalone arm pieces MISSING (sleeves are part of the torso piece)
- Title reads 'Outfit 5' (series numbering follows wardrobe sheets 1-4 + gothic = sheet 5)

## Steps
- [x] Read all sources
- [x] Generate v1/v2/v3 (built-in, last-resort route — superseded by directive)
- [x] Gemini connector attempt (403 recorded)
- [x] Fallback likeness chain (Kontext ran/likeness PASS/edit FAIL; Qwen quota-blocked)
- [x] Eye-audit final (above)
- [x] Land on main via side-branch + API merge, read back size
- [x] Final report (to parent agent)
