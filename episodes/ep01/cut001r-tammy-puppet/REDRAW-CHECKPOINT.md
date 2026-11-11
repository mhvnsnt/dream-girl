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

## Log
- 2026-11-11: checkpoint created. NEXT STEP: measure source anatomy bboxes, then generate
  Sheet A (head kit: face base + eyes library + mouth library).
