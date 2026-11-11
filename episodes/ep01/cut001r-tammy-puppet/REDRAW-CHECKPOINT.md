# CUT 001R — Tammy puppet piece REDRAW (production drawings)
Status: STARTED 2026-11-11. Supersedes pieces/ (geometric-mask set, OWNER-REJECTED 2026-11-11 08:42 CT).
Goal: every puppet piece REDRAWN as a complete production drawing — outline follows anatomy,
pieces extend UNDER neighbors (real overlap), so joints never gap. NO geometric masks anywhere.

## Source of record
- designs/tammy-figure-fullbody-v1.png (940x2282, approved full-body figure; blue hair, black
  off-shoulder cable-knit sweater dress, tablet in LEFT hand (viewer right), platform boots)
- designs/tammy-figure-cutout-v2-tablet.png (682x1007, tablet detail)
- docs/BIBLE.md Tammy face spec: very large wide-set dark eyes, heavy winged liner, long lashes,
  thin high-arched brows, igari blush cheeks+nose bridge, full glossy nude-brown lips (~50% fuller),
  small black CROSS tattoo under one eye, nose piercing, spiked choker + bat-wing heart pendant,
  warm brown skin LOCKED (never lightened), soft oval face (NOT a V-face).
- docs/production/CHARACTER-RIG-STANDARD.md: pieces = head, hair, torso, upper/lower arm, hand,
  thigh, shin, foot, eyes, mouth shapes; no clipping/stretching on basic poses.

## Required piece set (each a complete drawing on its own transparent canvas, in pieces-v2/)
[ ] hair_back            full fall behind body, complete silhouette
[ ] hair_front           bangs + front locks, complete
[ ] head_base            face base, features REMOVED (skin, ears, piercings, cross tattoo, blush base)
[ ] eyes_open / eyes_half / eyes_blink / eyes_happy   (L+R as one set per state, register on face base)
[ ] mouth_smile / mouth_open / mouth_a / mouth_i / mouth_u  (at least 5 swap shapes)
[ ] neck_choker          neck + spiked choker + bat-wing heart pendant, tucks under head and torso
[ ] torso                dress complete, shoulders extend under arms, hem complete
[ ] arm_L_upper / arm_L_forearm_hand   (sleeve overlap at elbow; hand complete w/ rings + nails)
[ ] arm_R_upper / arm_R_forearm        (mostly behind tablet)
[ ] hand_R               complete hand that grips the tablet
[ ] tablet               complete tablet, screen drawing intact
[ ] thigh_L / shin_L / boot_L / thigh_R / shin_R / boot_R
    (thighs extend under hem, shins under thighs, boots complete)

## Method
- media.generate_image with the source figure as reference, pieces drawn per-group on a FLAT
  SOLID GREEN background as production piece sheets; extract components with rembg
  (~/workspace/.venvs/rembg); register onto the canonical 940x2282 canvas by anatomical
  landmarks so the set reassembles onto the source pose. Hidden areas (thigh tops under hem,
  shoulder under hair, elbow caps) completed in-style (generative completion rule).
- Skin tone checked against source at every step (warm brown, NEVER lightened). Hair stays blue.

## Verification gate (all three, eye-checked by this lane before reporting)
[ ] 1. Tight-crop contact sheet of every piece (bbox crops, not full-canvas thumbnails)
[ ] 2. Reassembly: pieces stacked in draw order at rest vs source figure, side-by-side
[ ] 3. Joint test: each limb piece rotated +-8 deg around its joint pivot in PIL — no background
       showing through any joint
Proofs land in pieces-v2/proofs/. No owner approval claimed for anything — he gates in main chat.

## GUMBALL STRUCTURE MAPPING (addendum 2026-11-11 — measured from GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008)
Their file: view sets FRONTVIEW/BACKVIEW/FLOPPED + master; HEADCOMP = EYES / MOUTH / HEAD BASE /
EARS-sides; EYESCOMP 92 labeled frames; GB_MOUTH 444 labeled frames (per-emotion families);
arms split L_ARM + L_ARM_FRONT_PART at the joint; stage 2730x1625 @25fps (DG stays 24fps — noted,
not changed). FRONT set complete for CUT 001R; TQ view set is the NEXT set after this one.
Piece naming: DG_TAMMY_FRONT_<PART>.
- DG_TAMMY_FRONT_HAIRBACK        <- hair_back sheet B left (complete fall, pale underside strands)
- DG_TAMMY_FRONT_HAIRFRONT       <- hair_front sheet B right (bangs + front locks, inverted-U);
                                    doubles as HEADCOMP bottom layer w/ ears (their EARS-sides slot)
- DG_TAMMY_FRONT_HEADBASE        <- sheet A face: skin/ears/piercings/blush; features removed.
                                    DEVIATION (honest): ears are drawn ON the face base (their file
                                    keeps ears as the separate bottom HEADCOMP layer); side locks come
                                    from HAIRFRONT. Cross tattoo: Bible + addendum put the small cross
                                    UNDER HER EYE on the face base; sheet A's base lacks it, so her
                                    ACTUAL cross is transplanted from the source face onto the base at
                                    the registered cheek position in post (her own art, not a redraw).
                                    The two chest crosses are on the torso piece (sheet C ✓).
- DG_TAMMY_FRONT_EYES_<STATE>    <- OPEN / HALF / BLINK_01 / BLINK_02 / CLOSED_HAPPY + BLINK_CYCLE
                                    (assembled 4-frame strip open->half->closed->half)
- DG_TAMMY_FRONT_MOUTH_<FAM>_<SHAPE> <- families NEUTRAL + HAPPY, shapes REST A I O U F MBP L
- DG_TAMMY_FRONT_NECKCHOKER      <- sheet C small piece (neck + spiked choker + bat-wing pendant)
- DG_TAMMY_FRONT_TORSO           <- sheet C dress (shoulders + chest crosses + full hem)
- DG_TAMMY_FRONT_LARM / LARM_FRONT / RARM / RARM_FRONT / HAND_R / TABLET  <- sheet D (+D2 for R upper)
- DG_TAMMY_FRONT_THIGH_L/R / SHIN_L/R / BOOT_L/R  <- sheet E (thighs x4 drawn, best pair ships)

## Generation log (media.generate_image, source figure as reference, flat #00FF00 sheets)
- Sheet A head kit (gen/media-generation-sheeta-headkit-0-*.webp): featureless face base ✓ (ears,
  piercings, blush, brow chain; NO eyes/brows/nose/mouth), eyes rows: open / half / closed / happy ✓,
  mouths row of 5 (rest pout, O, A, IE, wide) ✓ — eye states remapped per addendum; mouths superseded
  by the full 2-family library sheet (next step) except as spares.
- Sheet B hair ✓ both pieces complete. Sheet C torso + neck/choker ✓ (torso INCLUDES a bare neck
  stub — kept on torso, tucks under head base; neck/choker piece overlays it).
- Sheet D arms+tablet: forearm+hand L ✓, gripping hand R (+cuff) ✓, tablet ✓ (screen sketch + heart
  bezel), long sleeve -> L upper arm ✓, diagonal sleeve -> R forearm ✓, bent one-piece arm = SPARE.
  MISSING: R upper arm -> Sheet D2 next.
- Sheet E legs ✓: thighs x4 (best pair), shins x2, boots x2 with ankle stubs (stub = overlap into shin).

## OWNER SETTEI — OUTFIT 2 (landed on main 2026-11-11 08:58 CT; addendum)
designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg + designs/tammy-outfit2-pieces-settei-OWNER-20261111.jpg
= Tammy OUTFIT 2 (black gothic dress, white filigree, combat boots, plush bear ninja bag) drawn AS
PRODUCTION ART: turnaround + labeled complete pieces (Head_Front lashes + PLAIN mouth,
Blue_Hair_Front_Bangs separate, Blue_Hair_Back, Upper_Torso_Gothic_Dress F/3/4/S, Pelvis_Skirt,
Upper_Arm_L/R, Forearm_L/R WITH SKIN CUFF at the wrist — the joint-cover solution, adopted,
Hand library Open/Peace/Phone Grip/Fist, legs+boots per view, choker props) + expression chart.
USE: piece-design reference for this redraw (boundaries, overlap cuffs, separate bangs, hand
library, plain-mouth base) AND build OUTFIT 2 as a wardrobe variant in the same structure
(shared head/hair/eye/mouth libraries; outfit-specific torso/arm/pelvis/leg pieces extracted
from the settei art itself).
FLAGS (carried, not silently adopted):
(1) Turnaround color key labels its HAIR swatch red — WRONG label; hair is BLUE in every drawing
    and stays blue. (Alt red-hair outfit exists in the sheet's section 02 as a separate variant.)
(2) SUPERSEDED — see verdict below.
(3) Turnaround hands sit lower/simpler than the pieces sheet — pieces sheet wins for hands.

## OWNER VERDICT ON THE SETTEI FACE (2026-11-11 08:59 CT — supersedes flag 2)
"This got her — she already looks like anime, likeness perfect." The SETTEI FACE IS Tammy's
accepted anime likeness (also logged in CAST.md, merge fc28e8f). APPLY: settei governs pieces AND
face for Outfit 2 production. For OUTFIT 1: match the settei's CLEAN PRODUCTION STYLE while
keeping the approved sweater outfit + tablet. CONSEQUENCE FOR THIS LANE: the painterly v4-style
redraw set (sheets A-G) stands as the structural/registration proof; the PRODUCTION Outfit 1 set
is being rebuilt in settei style (clean flat cel, settei face) on the same landmarks, and the
settei hair pieces (extracted from the owner's sheet) are shared by both outfits.
OPEN NOTE: the settei face draws a small under-eye beauty mark, not the Bible's cross tattoo —
carried as drawn per the verdict; flagged here for the owner, not silently resolved either way.

## Log
- 2026-11-11: checkpoint created; source measured (figure 940x2282; hair x7-702 y12-945; skin
  samples cheek (168,129,120), thigh (167,130,118) — the tone every redraw is checked against).
- Sheets A-E generated + eye-checked (see above). NEXT STEP: generate mouth library sheet
  (NEUTRAL + HAPPY families x REST A I O U F MBP L), Sheet D2 (R upper arm), BLINK_01 eye pair;
  then extraction + registration script.
