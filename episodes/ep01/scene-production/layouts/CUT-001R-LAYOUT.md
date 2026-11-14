# LAYOUT — CUT 001R: Tammy, colour-reveal performance
E-konte §2 (P-013–P-015). 4 s / 96 f @24fps / 192 f @48fps. Tier: **V4**.
Status: BUILT-NOT-GATED — v1+v2 puppet cuts exist, NO owner verdict; v2 defect:
open eyes at f80. **DO NOT build 001R douga until the production-line lane's
proof lands.** This sheet is the layout + background verification for the cut.

## THE CUT (e-konte §2, verbatim scope)
Idle weight shift, breath, head turn toward camera, one blink, hair sway.
Character on twos (48 drawings: C-01–C-46 + H-01–H-02), room BG plate
(2 parallax layers), sparkle/petal FX on threes (32: 24 petal + 8 sparkle).
Owner verdict gates CUT 002. 48-dps budget: 192 drawings (konte: 80 fresh).
First Tammy spoken line: *"oh. you're here."* (VOX-TAMMY, f61–84) — 3 words.

## LAYER STACK (Studio Orange — separate, composited at the end)
| Layer | Content | Source / file |
|---|---|---|
| BG-1 (far) | Poster wall + galaxy-projector stars + window light | `production/backgrounds/plates/ep01/001R/EP01_001R_BG_v002.png` (2304×1296, 120% overscan) |
| BG-2 (near) | Plush shelf + garland + ribbon (foreground parallax, fastest) | `production/backgrounds/plates/ep01/001R/EP01_001R_BOOK_v002.png` |
| Character | Tammy, full body, 3/4 front → toward camera; Outfit B (black knit off-shoulder sweater + spiked/bat-wing heart chokers); royal-blue hair; tablet in left hand low at side; black platform boots | Tammy puppet pieces (`episodes/ep01/cut001r-tammy-puppet/pieces/`, `pieces-v2/`, kit mouth/eyes) — sheet of record V4 (v1 eyes / v2 nose+lips / v3 body). Skin warm brown, LOCKED. |
| FX | Sparkle/petal layer on threes (32 drawings); one sparkle ignites at her cheekbone f85–92 | FX layer, separate (not baked into character or BG) |
| Composite | Truck-in 4% + drift 2% L over 96 f; BG-1 moves slower than BG-2 (parallax proves the move — the character does NOT slide) | Comp stage (production-line template) |

## CAMERA
- **CAM_001R_MS** (from `locations/tammy_room/cameras.json`): lens 32.0,
  loc [2.5, 0.55, 1.2], rot [89.22°, 0°, −3.14°], target [2.7, 4.2, 1.15].
- Shot: MS (head to mid-thigh — the V4 sheet's framing), eye-level, straight-on.
- Move: slow real drift — truck-in 4% over 96 f, drift 2% left. NO pan on a
  still — the character is redrawn every 2 frames.
- One horizon line per shot, shared by BG + character + props (skill rule).

## CAMERA PLAN (standing rule, owner 2026-11-14 ~11:50 CT)
- **Angle: eye-level MS — DELIBERATE, not default.** The parasocial look
  needs eye-level intimacy: the camera sits at her eye height so the look
  at f85 lands as a look AT the viewer. A low or high angle here would
  break the mystery (she would loom or shrink); eye-level is the choice.
- **Lens:** 32mm (CAM_001R_MS). **Perspective type:** 1-point room
  interior — the poster wall is the vanishing plane; the room's 1-point
  perspective is the diary space. BG perspective and character perspective
  match (Aeon Flux bar: never bad or amateur perspective in any frame).
- **Movement:** truck-in 4% + drift 2% L over 96 f; the frame tightens
  MS→MCU across the head turn (P-014) so the camera and the performance
  arrive together.
- **Per-beat camera:** A/B — the drift proves the move (BG-1 slower than
  BG-2, parallax, never a slide). C — the tighten arrives with her face;
  the gaze-arrival frame f61 is drawn for the exact frame the camera
  reaches MCU. D — the camera LOCKS on the look (no move — the hold IS
  the camera choice; the blink + hair settle carry the motion).
- **Douga drawn TO this camera:** the head turn is drawn for the MS→MCU
  tighten (her face grows as the frame tightens); the blink is drawn for
  the locked MCU. No drawing is made for a different angle and reframed.
- **Angle-play:** the restraint IS the plan for this cut. Wild angles
  belong to the fight/transformation cuts, not the 4-second look — no
  fisheye, no dutch here. (Recorded so the choice is visible, not assumed.)

## BACKGROUND PLATES — OWN-EYES VERIFIED 2026-11-14 ~11:47 CT
Preview read: `plates/ep01/001R/EP01_001R_preview.jpg`.
- **What is there:** full-colour room. Poster wall floor-to-ceiling, dense
  (LOVE LIVE / DREAM / STARLIGHT / FIGHT! / NO.1 / SHINE / CURSE posters,
  pink/purple/yellow). Plush shelf left (stacked lavender/white plush).
  Desk + pink chair right. String lights + balloons across the top.
  Matches e-konte §2.1 (poster wall + plush shelf + desk, full colour).
- **Plate character:** Blender-set render — clean, CG-flat. The anime read
  comes from the composite grade (pastel diary) + character + FX on top.
  That is the standing BG method (BLENDER_PLATE), not a defect — but the
  grade must be checked own-eyes at composite, because an ungraded plate
  reads as a 3D room, not an anime room.
- **FLAG — galaxy stars:** the e-konte §2.1 lists galaxy-projector stars in
  BG-1. Stars are NOT visible in the preview (ceiling shows string lights
  + balloons). Check the full-res BG v002 for the star field; if absent,
  add stars as a light/FX layer at composite time — do not repaint the
  plate for it. (Location bible: galaxy projector + ceiling stars are in
  the tammy_room set, so the render should carry them — verify, don't assume.)
- **FLAG — window light:** window light is a BG-1 element; the preview's
  light reads even/soft. The composite grade sets the morning window
  direction (left window per the location bible).

## BEATS (e-konte §2.2 — the timesheet is the checkable record)
| Beat | Frames | What happens |
|---|---|---|
| A. Settle + breath in | f1–24 | Weight on left leg; chest rises; shoulders lift; hair-front sways 1 strand. G1 (f1), G2 (f13, breath peak). |
| B. Weight shift | f25–48 | Weight L→R: hips shift 3 cm screen-right, left knee straightens, right knee bends, torso counter-rotates 3°, head stays level; hair-back swings with 1-frame lag. G3 (f25), G4 (f37, hardest key), G5 (f48). |
| C. Head turn toward camera | f49–72 | Chin lifts 2°, eyes LEAD the turn (gaze arrives f61, head follows f65–72); hair-front strands part; one strand catches on the choker and releases. G6 (f72). |
| D. One blink + hair settle | f73–96 | Blink: close f73–80, hold closed f81–84, open f85–92, hold open f93–96. Gaze DIRECTLY on camera from f85 — the parasocial look, held 4 frames, then the cut ends. Hair settles. |

## GATE (owner-gate frames)
- **P-015 / f96 (end pose):** eyes open, DIRECTLY on camera, soft smile
  (mouth closed, corners lifted 1 mm). Skin-tone + likeness check on THIS
  frame specifically (e-konte Flag F-01). If it is wrong, the cut does not
  pass, whatever the motion does.
- **P-014 / f61 (gaze-arrival frame):** eyes have arrived at camera, head
  still travelling — the most anime frame in the cut. Mark it on the timesheet.
- **v2 defect carried:** the v2 render shows open eyes at f80 (blink does
  not close). The proof/v3 MUST fix it — the blink is the cut's signature
  beat and a held-open eye at f80 breaks it.

## DELIVERABLES (when the proof lands and this cut is built)
MP4 (4 s, 96 f @24fps / 192 f @48fps per the settled master) + contact sheet
of all 48 character drawings (C-01–C-46 + H-01–H-02, numbered) + drawing-count
card (layers listed separately: body/face 46, hair 2, FX 32, BG plates 2).
Safety check + own-eyes gate. Stage to `cuts/ep01-scenes`, NO MERGE.
