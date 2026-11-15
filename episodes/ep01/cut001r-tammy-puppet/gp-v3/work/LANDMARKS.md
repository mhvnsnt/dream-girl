# LANDMARKS — measured from confirmed art (canvas 940x2282)
Source: designs/tammy-figure-fullbody-v1.png (owner-approved full-body figure, Outfit 1).
Method: HSV figure mask (sat>0.28 or val<0.55) + skin mask + own-eyes read.
Cross-check: KIT head registration (build_kit.py): eyes (324,249)/(510,247), brows
(324,192)/(510,190), head crop 250x370 @ S=1.85 paste (185,-30). Skin tone locked:
cheek (168,129,120), thigh (167,130,118). Hair blue. EARRING LAW: ears bare.

## FIGURE (source, px)
- Bbox: x 3–939, y 8–2277. Height 2270px.
- Hair crown top: (400, 15). Hair width at y=200: x 220–592.
- Face oval: top (400,130), chin (400,335), left (290,235), right (510,235).
- Eye line y~230; nose tip (420,285); mouth (410,310).
- Neck: x 350–440, y 330–395. Shoulder line y~405: L (170,405), R (585,405).
- Chest y~500 (x 150–640); waist y~780 (x 180–620); hips y~950 (x 120–650);
  hem y~1050 (x 57–667).
- Thigh L: hip (250,1050) -> knee (270,1400). Thigh R: hip (480,1050) -> knee (520,1400).
- Shin L: knee (270,1400) -> ankle (280,1900). Shin R: knee (520,1400) -> ankle (530,1900).
- Boots: L x 210–380, R x 460–600, y 1900–2270.
- Tablet: corners (640,450), (920,450), (920,750), (640,750).

## ARMS (source, px) — the critical measure
- Arm R = her RIGHT arm, viewer LEFT, hanging down:
  shoulder (180,410) -> elbow (115,700) -> wrist (80,1000) -> fingertips (60,1150).
  Upper arm ~308px, forearm ~301px, hand ~150px. TOTAL shoulder->fingertips ~750px.
- Arm L = her LEFT arm, viewer RIGHT, holding tablet:
  shoulder (565,410) -> mid (600,520, down the body's edge) -> elbow (645,640,
  HIDDEN behind the tablet) -> wrist (810,565) -> grip (850,560).
  Foreshortened (arm angles toward viewer). The elbow is NOT at (700,555) —
  that point sits on the tablet face and the line from the shoulder crosses
  the chest (corrected after own-eyes read of overlay v2, 2026-11-14).

## v2 DEFECT — MEASURED (f001 of cut001r-tammy-idle-96f.mp4, same 940x2282 canvas)
- Left arm (viewer left): sleeve cap y~550–650, x~145–300 (DETACHED from torso,
  shoulder line is y~450–500 in the frame). Hand (skin mass) at y~850, x 60–138.
  Arm span shoulder->hand ~300px vs ~750px correct = ~40% SCALE. Shoulder placed
  ~150px too low. Pieces detached with visible gaps (cap / forearm tube / hand
  are separate floating pieces).
- Face: WRONG likeness — different face (not settei/V4), short bob hair vs her
  long fall. Hair back piece misplaced (pink shape behind head).
- Right arm: reads as a flat strap; gripping hand oversized/blocky.
- Legs: too thin/long vs source (source thighs x144–300 / x323–582 at y1200).
- Blink: does NOT evaluate in the full render (eyes open at f80 — PROVENANCE.md:
  BLINK_NOT_IN_FULL_RENDER).
- v2 honesty labels (its own PROVENANCE.md): CUTOUT_PUPPET, SINGLE_ANGLE,
  TABLET_POSE, MISSING_CLIP, SYNTHESIZED_STAND-IN, DERIVED_LIDS, NOT AI_PLATE.

## OVERLAY RULE
Every v3 piece is placed against these landmarks. A piece whose bone or edge
does not sit on its landmark is wrong — fix the piece, never move the landmark.
Arm bones MUST match the arm table above (esp. left arm: 750px, shoulder y410).
