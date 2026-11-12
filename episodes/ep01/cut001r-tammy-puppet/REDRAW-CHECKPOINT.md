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

## REFINEMENT — LIKENESS LANGUAGES COEXIST (owner 2026-11-11 09:07 CT, CAST.md merge dde43a1)
The settei face is A main likeness language FOR PRODUCTION — it does NOT replace or demote the
other owner-accepted Tammy faces. The v4 sheet of record and every accepted, non-rejected
rendering stay valid art likenesses in their own right (covers / pinups / art use). Only REJECTED
renderings are dead. CORRECTION to my earlier wording in this file: the painterly v4-language
piece set (sheets A-G, pieces-v2/painterly/) is a LIVE parallel set, not a superseded proof —
both languages ship; the puppet for CUT 001R animation is built in the settei production language.

## STANDING USE — SETTEI = CANONICAL TRANSLATION PROOF (owner 2026-11-11 09:07 CT, CAST merge 29c1b24)
The Outfit 2 settei are the canonical exhibit of Tammy's REAL face and REAL body translated into
anime. Both settei sheets are fed as references in all redraw work alongside her photos (done for
sheets H/I/J: settei turnaround + pieces + the approved full-body figure); any drift in face or
body gets corrected against the settei + photos.

## RE-SCOPE — OWNER PRODUCTION RIG KIT + WARDROBE SHEETS (2026-11-11 09:10 CT, CAST merge 2542084)
Owner hand-delivered (via Gemini, on main): designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg
(bald base heads F/3/4/S/B; FACIAL RIG PIECES: eyes Open/Half-Closed/Blink-Closed/Wink; brows
Neutral/Confident/Raised; PHONEME MOUTHS A/E/I/O/U/Smirk/Closed in her glossy lips; 3 MODULAR HAIR
SYSTEMS cobalt/crimson/jet as front-bangs + back-drape layers per view) + wardrobe sheets 1-4
(black-hair horror bikini / platinum pink bikini / pink-hair bunny hat / blonde-fro crop tee; each
= turnaround + head/face/bare ears + modular hair + SEPARATED RIG PIECES & PROPS).
NEW SCOPE FOR THIS LANE: (1) EXTRACT production pieces from these sheets + the Outfit 2 settei
with clean segmentation along the DRAWN outlines (pieces are drawn separately already; region-
guided extraction, never geometric masks); (2) eye/mouth libraries come from the RIG KIT's facial
rig pieces, registered on the kit's base head; (3) EARRING LAW (owner, HARD): NO earrings
anywhere — the kit's base heads wrongly show hoops (generator artifact traced to an early Janae
sheet); strip/ignore in every extraction, ears stay BARE; (4) any generative redraw still needed
uses settei + these sheets as refs with a LIGHT touch ("she already looks like an anime character,
you don't need to do too much"). The three gates stay: tight-crop sheet / reassembly vs source /
joint test — now run against extractions from THESE sheets. My generated sets (painterly A-G,
clean H/I/J) remain as the likeness-language alternates + the sweater-outfit body source until
the kit-headed assembly passes the gates.

## Log
- 2026-11-11: checkpoint created; source measured (figure 940x2282; hair x7-702 y12-945; skin
  samples cheek (168,129,120), thigh (167,130,118) — the tone every redraw is checked against).
- Sheets A-E generated + eye-checked (see above). NEXT STEP: generate mouth library sheet
  (NEUTRAL + HAPPY families x REST A I O U F MBP L), Sheet D2 (R upper arm), BLINK_01 eye pair;
  then extraction + registration script.

## KIT HEAD v2 — RESOLVED (2026-11-11 PM)
- The kit head zoom (/tmp/kit-head-zoom.png, pre-v2) proved the ORIGINAL rembg head still carried FULL silver triple-hoop earrings (my first strip removed only 207 bright px; the hoops are dark gunmetal + hang below the lobes) AND the kit hair_front extraction was BROKEN at the source: rembg returned the bangs' face-window FILLED with a semi-transparent veil (partial alpha 16,709 of 32,300 px; only 145 fully opaque) — that veil was the white blob over the face in the first kit assembly, and the hair barely existed at all.
- FIX: ALL kit regions re-extracted from the sheet by BACKGROUND-DISTANCE KEYING (bg = neutral gray (208,207,208); alpha ramp (dist-16)/30) — partial-alpha counts dropped to ~100-580 px per piece (clean). Hair systems now extract fully (cobalt back 38,426 full-alpha px vs 4,933 before).
- EARRING LAW v2 on the new extraction: dangle boxes below the earlobes cleared (crop y236-305, x0-62 / x188-250) + silver-zone strip + barbell-metal recolor in the rim bands (15 px) + detached-comp cleanup. VERIFIED numerically on the built canvas piece: HEADBASE hoop zones (60x60 at canvas (250,534) and (580,534)) contain ZERO opaque px; in the final assembly the same sample points read SKIN (205,143,115) / (194,133,106), not metal — ears are BARE in the kit assembly. The dark arcs at the very top edge of small proof crops were the hair_back's own dark-blue shading strands, not earrings (measured: fully blue + opaque).
- Kit assembly v2 (proofs/proof-kit-*.png): cobalt bangs sit correctly over the forehead; kit eyes/brows/mouth register on the kit face; joint test on the kit-headed assembly: 6/6 joints worst gap 0.
- RESIDUAL (honest): kit brows sit slightly high vs the head's own brow line at this registration (the kit head carries its own brows+nose+closed mouth drawn in; the separate brow/eye/mouth pieces overlay them — in production the drawn-in features of the base head are the guide; if double-brow reads wrong in motion, drop the separate BROWS layer or nudge -8px). Kit mouth target y434 sits over the head's drawn mouth line as intended for swaps.
- Wardrobe sheet extractions (step 4 of the re-scope) NOT started — time spent on the kit head v2 fix; they remain the next lane step after O2 region-guided re-extraction. Tooling directive (Gemini connector -> likeness chain -> built-in) noted: no generative completion was needed for the kit build (pure extraction); route logging applies when generation is used.

## O2 "BLUE POLLUTION" — DIAGNOSIS CORRECTED (2026-11-11 PM, measured end-to-end)
The summary-era claim "O2 torso/pelvis centers sample BLUE, comps test clean" was HALF right and mis-located:
- The settei comps ARE clean: S_c253 blue-frac 0.000 at every alpha threshold (alpha is near-binary: only 15 semi px), S_c624 same.
- The built O2 TORSO piece is DARK and correct at its true center (canvas (410,560) = (41,36,40); (410,800) = (66,66,69)). The blue (42,84,160) I sampled earlier at "(410,700)" is the HAIRBACK showing through a HOLE: the O2 torso silhouette has ~50,127 interior transparent px (rows 480-945) — the settei torso front's open/lace center panel region is genuinely unfilled in the extraction (bg-distance alpha dropped the sheet-white filigree panel). At canvas (410,700) the TORSO piece itself is transparent (measured (0,0,0,0)), so the back hair drape (opaque there, hair fall spans x108-664 at y700) shows through the chest.
- The "legs sample = background pink" claim: LEGS piece bbox is (140,1230)-(680,2230) — legs simply start at y1230; the pelvis covers 900-1215, so the sample point fell in the 15px seam/outside. Not a placement bug per se; the pelvis-to-legs seam (1215 vs 1230) is a real 15px gap band only covered by the pelvis bottom edge — flag for the rig stage.
- NET: O2 needs ONE real fix, not a re-extraction: fill the torso's interior lace-panel holes with the settei's own panel treatment (sheet-white filigree on black — extract the panel region from the turnaround front figure OR fill holes with near-black + filigree tint sampled from S_c253's edge pixels). Until then, O2 assembly reads blue through the chest — DO NOT present O2 as finished. The hole-fill is the next lane step alongside wardrobe extractions.

## WARDROBE SHEETS 1-4 — 03-PANEL EXTRACTIONS DONE (2026-11-11 PM)
Method: panel region (1225,640)-(2010,1130) of each 2048x1143 sheet (layout verified visually on W1 + W4; all four sheets share the Gemini layout), background-distance keying with bg sampled from the sheet's own top-left corner (W4's first pass failed: the original sample point landed on a dark garment (190,128,99) and merged the whole panel into one comp — re-sampled to (223,207,207) and re-ran clean). Script: pieces-v2/extract_wardrobes.py. Output: pieces-v2/wardrobes/{wardrobe1..4}/piece_NN.png (tight crops, panel coords in the run log).
- wardrobe1 (jet-black hair, horror bikini): 15 real pieces + 3 label-strip fragments. Real: torso+arms body (2 comps), bikini top, bikini bottom, choker, clown phone case, socks+boots (2), hands (2), plus panel-edge partials. 
- wardrobe2 (platinum, pink bikini): 16 real pieces + 3 label fragments (same layout; two small comps at (143,123)/(314,123) are the 01-panel heads bleeding over the panel border — ignore, they belong to section 01).
- wardrobe3 (pink hair, bunny hat): 11 real pieces + 3 label fragments — bunny-hat body group (3 comps at y155-301), skirt/body comp (111,254), hands (2), lower pieces.
- wardrobe4 (blonde fro, crop tee): 15 real pieces + 3 label fragments — torso tee, sleeves (2), pelvis & briefs (2 comps), thighs (2), arm, GameCube controller, hands (2).
- Label fragments (bboxes y0-45 in panel coords) are the "03 SEPARATED..." header text — named in the inventory, NOT production pieces; delete or ignore at rig time.
- NOT done for wardrobes: registration onto the canvas (pieces sit as tight crops), naming to DG_TAMMY_W<N>_FRONT_<PART> (needs a per-piece ID pass against each sheet's labels), and the 01/02 sections (heads/hair) — the kit already supplies the head system; wardrobe hair variants extract the same way when a wardrobe goes into production.
- EARRING LAW check: W1/W4 01 sections are titled "HEAD, FACE & BARE EARS" by the owner himself and the front heads draw bare ears — no earrings seen in the 03 panels.

## LANE STATE AT THIS REPORT (2026-11-11 PM)
DONE + ON MAIN: painterly set (38 pcs, joint test pass; final reassembly visual unverified), clean settei-style O1 set (25 pcs, 3 gates run), O2 set (14 pcs — torso lace-panel hole fill still owed, see diagnosis above), KIT set (21 pcs — assembly + joint test pass, bare ears verified), wardrobe 03-panel extractions (57 real pieces across 4 wardrobes, unregistered).
NEXT STEPS IN ORDER: (1) O2 torso hole fill; (2) kit production assembly into the Blender puppet (parent lane); (3) wardrobe piece ID/naming + registration when a wardrobe is called into production; (4) TQ view set after FRONT gates pass with the owner.

## WARDROBE COUNT CORRECTION (2026-11-11 PM — supersedes the "57 real pieces" line above)
A recount after the W4 re-run (which overwrote all four folders) shows 104 piece files total across wardrobes/ (W1 27, W2 35, W3 24, W4 18). The earlier per-wardrobe "real piece" counts came from the FIRST run's logs and undercount W2/W3 (small comps 900-3,400 px that the first summary treated as fragments are saved files too). Honest inventory: 104 extracted component files, of which 12 are header-label fragments (3 per sheet) and an unknown-but-small number are partial/bleed comps from neighboring sections (e.g. W2's two 01-panel head fragments). The rest are genuine 03-panel pieces. A per-piece ID/naming pass remains owed before any wardrobe enters production — do not quote "57" or "104" as the production piece count; quote "104 extracted comps incl. fragments, ID pass pending."
