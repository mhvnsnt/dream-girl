# Character Rig Standard — Blender Cutout Puppets (FLA-style)

Owner goal: Muse builds correct character rigs quickly (days, not months).

## Starting Assets
- Use the cutout PNGs already in designs/ (cutout-janae.png, cutout-montray.png, cutout-quezada.png, etc.).
- Separate pieces: head, hair, torso, upper arm L/R, lower arm L/R, hand L/R, thigh L/R, shin L/R, foot L/R, eyes, mouth shapes.
- If pieces are not separated, separate them first (Clip Studio, Photoshop, or Blender).

## Blender Rig Process (target: 1–3 days per character)
1. Import pieces as image planes or Grease Pencil layers.
2. Create armature:
   - Root → torso → head
   - Shoulder L/R → upper arm → lower arm → hand
   - Hip L/R → thigh → shin → foot
3. Parent pieces to bones (Ctrl+P → Automatic Weights with Empty Groups, or direct bone parent for hard pieces).
4. Add control bones + constraints for easier animation.
5. Eye and mouth swap system (visibility or material slots).
6. Test with simple walk or pose cycle on twos.
7. Export or keep as .blend for production.

## Quality Checks
- Body proportions match Bible / real refs (especially thickness for Janae).
- No whitewashing.
- Pieces don't clip or stretch unnaturally on basic poses.
- Can be animated at 12 drawings/second without looking like a still.

## Existing References
- designs/cutout-*.png
- Bible notes on 2D cutout puppets and Gumball structure.
- Research: empty weights method, deformation + control bones.

## THE REAL GUMBALL FILE — MEASURED STANDARD (read 2026-11-11 from the actual production puppet)
Source on disk: ~/workspace/agent-ops/fla-puppets-program-2026-10-30/gumball/GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008 (.fla + XFL) + GB202REMOTE_Sc094 scene file. This section REPLACES any generic description of "the Gumball method" — build to the file, not to the phrase. (Donor stays reference-only; structure is the lesson, never their art.)

- 61 symbols. Complete separate symbol sets per VIEW: BACKVIEW / FLOPPED / FRONTVIEW + master set, each with its own puppet assembly container (ORIGINAL_PUPPET_<VIEW>_v001). Stage 2730x1625 @ 25fps (DG stays 24fps per ANIME-PRODUCTION-STANDARDS — noted difference).
- HEAD = a COMP of 4 layers, draw order: EYES / MOUTH / HEAD BASE / EARS. The base carries no eyes, no mouth.
- EYES = a LIBRARY symbol (EYESCOMP, 92 frames) of LABELED states: STD_EYES, CLOSED_EYES, STANDARD_EYES_01-04, closed variants (HAPPY/ANGRY/SERIOUS/SQUASH/DESPERATE), BLINK_01, BLINK_02, SNEEKY, special-expression ranges, ASSEMBLED ANIMATED BLINK EXAMPLES (whole cycles as labeled ranges), plus a WHITE_MASK layer for the eye whites.
- MOUTH = a LIBRARY symbol (GB_MOUTH, 444 frames) of LABELED per-emotion lip-sync sets: HAPPY and SAD families, each REST, B, P/M, N/S, F, O_01-03, O/U/W, L_01-02, A_01-03, A/I, CH/S; plus MOUTH_HOLD_POSE and a CHEWING_CYCLE.
- ARMS split at the joint with a FRONT part: L_ARM + L_ARM_FRONT_PART (and FRONTVIEW_ARM + ARMFRONT). LEGS are per-side view symbols. BODY = BODYCOMP.
- DG piece naming follows their pattern: DG_<CHAR>_<VIEW>_<PART> (e.g. DG_TAMMY_FRONT_EYES, DG_TAMMY_FRONT_MOUTH, DG_TAMMY_FRONT_HEADCOMP).
- A character is NOT rig-ready until: view comp assembled, eye library with labeled states + one assembled blink cycle, mouth library with at least NEUTRAL + HAPPY phoneme sets, limbs split with front parts. Owner rejection 2026-11-11: geometric mask-cuts of a flat figure are NOT pieces under any circumstance.
