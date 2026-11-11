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
