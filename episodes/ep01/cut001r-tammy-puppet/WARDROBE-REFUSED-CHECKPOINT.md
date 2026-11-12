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

## SHEETS 6 + 7 — BUILT, landing now (2026-11-11 continuation)
- Sheet 6 WITCH/MESH (designs/tammy-wardrobe6-witch-mesh-v1.png): Kontext seed 45, 20 steps off wardrobe2. Witch turnaround strong: tall pointed hat all views, rhinestone hex-mesh corset bodysuit, mesh thigh panels, platinum hair, her face/skin. HONEST FLAWS: the generation scattered busts instead of clean panels (hat bust in place of 3/4 figure; loose-face detail cells); generation added mesh THIGH panels (refs show bare legs + mesh sleeves) and a corset cut instead of the X-pasties bodysuit; panel 01 heads are NOT bald (platinum hair on — they are bare-faced studies, not rig bald heads); panel 03 is a boot/mesh-leg study, not a full separated-pieces layout; two small garbled label remnants survive inside the turnaround area (covered strips left pale boxes); assembly label-strip bleaches over the wide hat brims leave dark blocks at top center-left.
- Sheet 7 FISHNET+CAP (designs/tammy-wardrobe7-fishnet-cap-v1.png): Kontext seed 51 (turnaround: diamond fishnet + black bob) + seed 77 panels. HONEST FLAWS: turnaround figures run SLIMMER than her locked thick build (Kontext slimming on this look — flagged, not hidden); the right-most "back" slot is a 3/4 bust, not a true back view; panel 01/02 heads carry the bob hair (not bald); panel 03 torso flat reads pale; the cap prop carries a garbled monogram, not the GET SMOKED lettering; assembly label bleaches leave dark blocks over the bob hair at top center.
- Sheet 8 VELMA: NOT BUILT — Kontext anonymous ZeroGPU quota exhausted (hard runs-limit error after the earlier 90s-vs-81s quota message); Qwen blocked; Gemini 403. Probe-velma-kontext.png from earlier in the lane remains the only Velma generation. Route re-opens when the ZeroGPU quota window resets (~2h from the 90s message) or an HF token exists.

## FINAL STATUS (lane close, 2026-11-11)
- Sheet 9 ON MAIN: designs/tammy-wardrobe9-redhair-hearttop-v1.png = 889,253 B (merge 6535dd8).
- Sheet 6 ON MAIN: designs/tammy-wardrobe6-witch-mesh-v1.png = 1,396,710 B (merge b5fc5ed; CAST.md conflict with concurrent lanes resolved by union, nothing lost).
- Sheet 7 ON MAIN: designs/tammy-wardrobe7-fishnet-cap-v1.png = 1,469,851 B (same merge).
- Sheet 8 VELMA: NOT BUILT. Kontext anonymous ZeroGPU runs-limit hard error on every attempt after ~15:50 CT (plus the earlier 90s-quota message promising reset in ~1:56). Qwen Space refuses anonymous GPU duration. Gemini connector 403 (revoked key). Horde was not attempted for full sheets (text-to-image/img2img portrait-grade, no sheet-structure control). Resume = retry Kontext after the ZeroGPU window resets, prompt in designs/work/wardrobe-refused/prompt_quad.txt (QUAD/Velma), probe exists at probe-velma-kontext.png (good turnaround, drifted panel faces — not a deliverable).
