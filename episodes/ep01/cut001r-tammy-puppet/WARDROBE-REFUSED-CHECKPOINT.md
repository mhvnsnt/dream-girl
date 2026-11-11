# WARDROBE SHEETS 6–9 — the Gemini-refused looks (lane checkpoint)

Task: build Tammy wardrobe sheets 6–9 in the owner's wardrobe format (turnaround + 01 HEAD/FACE/BARE EARS + 02 MODULAR HAIR + 03 SEPARATED RIG PIECES & PROPS), on Muse's likeness chain.
Likeness of record: settei pair (tammy-outfit2-*-settei-OWNER-20261111) + rig kit (tammy-rigkit-baseheads-hair-OWNER-20261111.jpg). Skin = settei warm brown, NEVER lightened. Ears BARE — no earrings ever. No screenshot chrome / censors / stickers in outputs.

## The four looks
- SHEET 6 — WITCH/MESH: platinum wig + bangs, tall black witch hat, black rhinestone fishnet-mesh bodysuit, black X pasties, fishnet sleeves. Refs: cast-refs/tammy-ref-witch1.png, witch2.png
- SHEET 7 — FISHNET + CAP: black bob + bangs, nude large-diamond fishnet bodysuit, red "GET SMOKED" cap prop. Refs: cast-refs/tammy-ref-fishnet-back.png, fishnet-cap.png
- SHEET 8 — VELMA: brown bob + bangs, black glasses, orange turtleneck, red skirt, orange knee socks. Refs: cast-refs/tammy-ref-velma1.png, velma2.png
- SHEET 9 — RED HAIR HEART TOP: long crimson hair + fringe, black heart strappy top, black off-shoulder cardigan low. Refs: cast-refs/tammy-ref-redhair-hearttop1.png, hearttop2.jpg

## Route order (per look)
1. Gemini connector gemini_edit.py — ONE attempt; record exact error; move on.
2. Likeness chain (local-free-image-gen): likeness_gen.py Kontext → Qwen (rewrite_prompt=False) → Horde low-denoise. Face-likeness + style_hold gate every output.
3. AI Horde img2img (local-free-ai-edit) as needed. Built-in media gen LAST.

## Progress
- [x] 2026-11-11 ~09:16 CT — checkpoint created. Next: read refs + format sheets with own eyes.
- [x] Format studied: wardrobe2 (turnaround FRONT/3/4/SIDE/BACK + dashed guides; 01 bald base heads w/ marks: winged liner, inner-highlight, under-eye dot, brow dots, septum+nostril piercings, bare ears; 02 hair layers on ghost heads; 03 deconstructed body + garment pieces + separated hands) + rig kit (phoneme mouths, eye states, 3 hair systems incl. CRIMSON FRINGE — direct ref for sheet 9; note rig-kit base heads wrongly show hoops — banned in outputs).
- [x] All 8 refs studied own-eyes. Look sheets written into prompts below.

## Route 1 — Gemini connector (one attempt per look) — DONE, DEAD
- All four looks (velma/witch/fishnet/redhair): `request failed: HTTP Error 403: Forbidden` (gemini_edit.py, gemini-2.5-flash-image, credential attached via surrogate). Consistent with the 2026-11-10 key revocation. Route closed; per law, moving to route 2 without stalling.

## OWNER PRIORITY CORRECTION (2026-11-11 09:21 CT)
- "You were supposed to make one of the new pictures I sent you, not a redo of the old outfit." ORDER REVERSED: SHEET 9 (red hair heart top) FIRST and delivered before the others; then witch/mesh, fishnet+cap, Velma in any order.
- Route-test note: a Kontext probe was run on wardrobe2->Velma purely to prove the chain end-to-end (it worked: likeness held in panel 01, outfit swapped cleanly; known Kontext behaviors: turnaround/panel-03 follow the source sheet's content, titles copy the source). Probe is NOT a deliverable.
- Earring precision: owner ACCEPTED the gothic pieces sheet WITH its drawn hoops as a kept artifact — nothing retro-fixed or deleted. The no-ADDED-earrings rule governs only new generation. All new sheets: bare ears.

## SHEET 9 (red hair heart top) — BUILT, landing now
- Route: Gemini 403 (dead key). Kontext (FLUX.1-Kontext-dev HF Space) WORKED; Qwen-Image-Edit refused anonymous runs ("requested GPU duration 240s larger than maximum allowed", both 40 and 20 steps); ZeroGPU anonymous quota also hit mid-run once.
- Build: Kontext turnaround from wardrobe2 (v3 — skin held on face/torso; honest note: its 3/4 + side legs render lighter like the filter-lightened refs — flagged, not hidden) + Kontext panel fixes (rig-kit bald heads panel, hair-layers panel, garment pieces panel) assembled in PIL per the wardrobe format. Earring artifacts Kontext copied from the rig kit were cleaned (component fill); panel-01 back heads retain ~2px dots where hoops merged into the ear outline — disclosed in final report.
- Verification: own-eyes full-sheet check; measured skin tone panel-01 vs wardrobe2 face = delta R 8.2 (match). No screenshot chrome/stickers/censors. Title/labels drawn in PIL (model text is garbled on every route — replaced, not shipped).
- File: designs/tammy-wardrobe9-redhair-hearttop-v1.png
- NEXT: sheet 6 witch, then 7 fishnet, then 8 Velma (3 refs incl. quad Variant 3).
