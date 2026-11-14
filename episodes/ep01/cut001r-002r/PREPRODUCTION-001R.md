# CUT 001R — PRE-PRODUCTION PACK (generated version)
Lane: 001R Tammy generation | Workdir: ~/workspace/_tammy-001r-generation-20261114/
Branch: cuts/001r-002r-production | NO MERGE
Source: storyboard-e-konte-v1.md §2 (lines 509-640) — verbatim scope, not expanded.
Status: PRE-PRODUCTION GATE — own-eyes gate before generation.

## 0. What this cut is
- **Placement:** first cut after the title card. The colour reveal lands ON Tammy, in her room, in full colour, in 16:9.
- **Length:** 4 s | 96 f @ 24 fps | 48 character drawings on twos.
- **Scope:** idle weight shift, breath, head turn toward camera, one blink, hair sway.
- **Purpose:** prove the whole pipeline end to end on the lead before any other character is rigged. Owner verdict gates CUT 002.
- **Method:** GENERATED — 2D drawings via free generation routes (Horde img2img, reference-driven from the approved V4 sheet + settei). Pieces via the Harmony cutout method, but the pieces come from GENERATED art, not hand-tooled.

## 1. Konte / layout (the frame the 48 drawings live in)
- **Setting:** Tammy's room, diary space — pink, ribbons, plush shelf. BG plate, 2 layers with overscan for a slow real camera drift (camera moves, drawings don't slide):
  - **BG-1 (far):** poster wall + galaxy-projector stars + window light (painted wider than frame, 120% overscan).
  - **BG-2 (near):** plush shelf + garland + ribbon (foreground parallax, moves fastest).
  - Both plates FULL COLOUR — the pull into colour completed on the title card; Tammy is the first character seen in it.
  - BG plate source: EP01_001R_BG_v002.png (old) or v003 (upgraded, queued) — owner decides; the character drawings are BG-independent (plain background, layered separately).
- **Character:** Tammy, full body, standing in her room, 3/4 front, facing slightly away from camera at the start, turning toward it.
  - Outfit B: black knit off-shoulder sweater + spiked / bat-wing heart chokers (her v2 outfit).
  - Hair royal blue (main). Tablet in her left hand, held low at her side (her kit — part of her, not a prop).
  - Boots: black platforms. Skin: warm brown, locked. Face: V4 composite (v1 eyes / v2 nose+lips / v3 body).
- **Camera:** MS (mid shot, head to mid-thigh). Eye-level, straight-on.
  - **Slow real drift:** camera trucks in 4% over 96 f and drifts 2% left (BG parallax proves the move — BG-1 moves slower than BG-2; the character does NOT slide). No pan on a still — the character is redrawn every 2 frames.
- **Likeness lock (binding):** V4 sheet (v1 eyes, v2 nose+lips, v3 body official), settei face, warm brown skin NEVER lightened, thick curvaceous body NEVER slimmed, royal blue hair, black knit off-shoulder + chokers, tablet in left hand.
  - Generation reference = approved V4 sheet main panel + settei 3/4 view. NEVER the rejected puppet or the 3D base.

## 2. Color script
- Universe language: diary pink vs near-black. Sailor Moon hot pink #FA00A7 (anchor), diary pink #FD62A3, pale paper pink-white #F4EAEC, near-black #060507, dark slate #191C24. Universe master palette: 24 colors (COLOR-KEYS.md / universe-palette.gpl).
- Tammy: royal blue hair, warm brown skin, black knit dress, spiked choker + bat-wing heart choker (silver/pink heart), cross tattoo under eye, face gems, coffin nails, black platform boots.
- Room BG: pink walls, poster colors (hot pink, teal, yellow-black stripes, black moon posters), plush pastel shelf, warm window light (interior morning).
- Light: soft window light from upper left (matches room plate v002); character sits IN the room's light (no flat pink-card look in the final frame — the drawings are generated on a plain background for layer separation, the light is matched at assembly).

## 3. Performance, beat by beat (96 f, 48 character drawings on twos)
| Beat | Frames | What happens (drawn) | Genga |
|---|---|---|---|
| A. Settle + breath in | f1–24 | Stands, weight on left leg, right knee soft. Chest rises on in-breath; shoulders lift 2mm; hair-front sways 1 strand. Tablet hand still. | G1 (f1, settle pose), G2 (f13, breath peak) |
| B. Weight shift | f25–48 | Weight left → right: hips shift 3cm screen-right, left knee straightens, right knee bends, torso counter-rotates 3°, head stays level. Hair-back swings with hips, 1-frame lag. | G3 (f25, shift start), G4 (f37, shift mid), G5 (f48, weight on right, settled) |
| C. Head turn toward camera | f49–72 | Head turns 3/4-away → 3/4-toward: chin lifts 2°, eyes lead the turn (gaze arrives f61, head follows f65–72). Hair-front strands part; one strand catches on choker and releases. Breath out across the turn. | G5 (f48, pre-turn) → G6 (f72, turned, eyes on camera) |
| D. One blink + hair settle | f73–96 | Blink: eyes close f73–80 (half → closed), hold closed f81–84, open f85–92 (half → open), hold open f93–96. On the open, gaze DIRECTLY on camera — the parasocial look, held 4 frames, cut ends. Hair sway settles. Breath out completes; weight stays right. | G6 (f72) → blink drawings f73–92 → end pose f96 (= G6 refined, eyes open on camera) |
- **Genga total: 6 keys** (G1 f1, G2 f13, G3 f25, G4 f37, G5 f48, G6 f72).
- **Douga: 48 character drawings on twos** (one fresh character drawing every 2 frames across 96 f). Hair sway is its own mini-cycle inside the 48 (hair-back and hair-front separate layers, 10 of the 48).
- **Line:** "oh. you're here." f61–84 (mouth: closed → O ("oh") → soft smile ("you're here") — 3 mouth shapes). Head-turn and blink do NOT move if the line changes.
- **FX:** sparkle/petal on threes. Three petals drift across the frame; one sparkle ignites at her cheekbone and fades (small — one, not a shower).

## 4. Timesheet (96 f — every drawing numbered)
See TIMESHEET-001R.csv (companion file): columns f, beat, drawing_id (C-01..C-48), genga?, eyes, mouth, hair, BG layer, FX, notes.
- Drawing IDs: C-01..C-48 (one per 2 frames, f1, f3, f5, ... f95).
- Genga map: G1=C-01 (f1), G2=C-07 (f13), G3=C-13 (f25), G4=C-19 (f37), G5=C-25 (f48→f49 boundary; C-24 f47 / C-25 f49), G6=C-36 (f71→f72; C-36 f71).
  - Exact: C-01 f1, C-07 f13, C-13 f25, C-19 f37, C-25 f49 (G5 settled, f48), C-36 f71 (G6, f72).
- Blink drawings: f73 (C-37 half), f75 (C-38 closed), f77 (C-39 closed), f79 (C-40 closed), f81 (C-41 held closed), f83 (C-42 held closed), f85 (C-43 half), f87 (C-44 half-open), f89 (C-45 open), f91 (C-46 open), f93 (C-47 hold open), f95 (C-48 end pose = G6 refined).

## 5. Panels (manga p.04 panel 3, p.05 panels 1–2)
- **P-013 / p.04 panel 3:** Tammy mid weight-shift (~f37): hips right, torso counter-rotated, hair-back mid-swing, tablet low in left hand, room BG full colour behind her (plush shelf left, poster wall right). Face 3/4-away; cheek, cross tattoo under eye, winged liner from the side. Expression neutral, breathing, unbothered.
- **P-014 / p.05 panel 1:** Tammy mid head-turn (~f65): eyes arrived at camera, head still travelling — gaze-leads-the-head, the most anime frame in the cut. Eyes v1, very large, round, glossy, sparkle highlights; winged liner; lashes top and bottom. Blush draped across cheeks and nose bridge (heavy pink, doll/igari). Lips full, glossy, nude-brown, soft pout, closed. One hair strand caught on the bat-wing heart choker. Caption (handwritten, bottom): *"oh. you're here."*
- **P-015 / p.05 panel 2:** Tammy post-blink (f96 end pose): eyes open, DIRECTLY on camera, soft smile (mouth closed, corners lifted 1mm). Hair settled, one strand still moving. Weight on right leg, tablet at side, choker catching window light. **This frame is the CUT 001R delivery still and the owner-gate frame: if this frame is wrong (likeness, skin, eyes, hair), the cut does not pass, whatever the motion does. Skin-tone check on this frame specifically.**

## 6. Generation spec (how the 48 drawings get made)
- **Route:** AI Horde img2img (driver: horde_001r.py, adapted from the proven V2 poster lane horde_posters_v3.py). "r2": false (base64 inline — R2 downloads fail through the egress proxy). Models: WAI-NSFW-illustrious-SDXL, NTR MIX IL-Noob XL, Nova Anime XL. "nsfw": true routing flag + softened prompts (Tammy fully clothed, no exceptions). Gemini 403 — DO NOT USE. Leonardo only if free credits check out. Route-switch on failure.
- **Reference:** V4 sheet main panel (cropped) + settei 3/4 view. img2img denoise 0.45–0.60 (likeness hold + pose change). Every output gated own-eyes vs the likeness lock; drifted faces FAIL and are regenerated.
- **Format:** 1024x576 (16:9, multiple of 64), character on a plain soft-pink background for clean layer separation (BG plate is a separate layer). MS framing (head to mid-thigh), 3/4 front, eye-level.
- **Order:** genga G1–G6 first, gated, then douga C-01..C-48 (genga ARE six of the 48; the other 42 are inbetweens).
- **Measure:** drawings/sec from files, never guessed. Target tier: V3/V4 2D. Delivery rule: no delivery until the drawings read V3/V4.

## 7. What is OUT (rejected / unapproved — see REJECTION-RECORD.md)
- cut001r-v2 puppet idle, Blender proof clip, 3D Tammy rig as episode asset, cut001 weight-shift draft v1, satsuei v1 proof. Files stay on disk as records. NOT in the episode pipeline. No lane slips them in again.

## 7. Owner rules added during generation (2026-11-14, binding — staged copy reflects current canon)
- **EYE COLOR (voice call ~17:16 CT):** NOT locked; variation is NOT a defect. DEFAULT brown/amber eyes — the color in C-15 (batch-1 contact sheet 2, bottom row center) — MOST of the time, instead of blue. Blue is an accepted variant. Color can change non-canonically with feeling, like JoJo. Nothing locked until he decides the final color (probably the middle-bottom brown). NEVER fail a drawing on eye color alone. (Eye SHAPE stays V4 v1 eyes; this rule is about COLOR only.) All 48 douga were gated under this rule; the 5 frames first failed on eye color (C-03, C-11, C-26, C-27, C-30) now pass.
- **NO STILLS WITH PANS AND ZOOMS (AGENTS.md, ~16:38 CT):** NEVER make anything with stills with pans and zooms unless he explicitly says he wants V1 or specifically asks for stills with pans and zooms. Stills with pans/zooms are V1 language — almost worse than V1, like Microsoft Word slideshows. This cut is compliant: real drawings on twos, 12 dps measured from files, no zoompan anywhere. The 4% truck-in is a satsuei camera move over the BG plate, not a still standing in for character motion. If a shot cannot be made as real drawings/motion, stop and report the exact blocker — never reach for zoompan.
- **BUILD ≠ USE GATE:** approval to BUILD the 3D room/rigs was never approval to USE them in the episode. These generated 2D drawings are the episode material for 001R; no 3D asset appears in the cut.
