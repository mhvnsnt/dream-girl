# LAYOUT — CUT 102: Montray, the bowl
E-konte §3, CUT 102 (P-018–P-019). 20 s / 480 f @24fps / 960 f @48fps.
Tier: **V4/V5** (lesson talking + trick; landing impact on ones = V5 peak).
Status: OWED — CUT #2. Layout + background plates verified below; douga after
the production-line proof (001R) lands, cut by cut.

## THE CUT (e-konte §3)
- **P-018 (first half):** Skate park, morning. Montray in white patched
  jumpsuit + Champions cap, arms open, teaching two kids
  (#universityofskate — background characters, drawn simply, no likeness
  locks). Pink board leans on the bowl lip. He demonstrates a stance:
  knees bent, arms out, big grin. Steps on f1–120 (twos); stance demo
  f121–288 (twos, grin builds); pushes off f289–480 (twos, board rolls).
  Line [PH]: *"like this — knees soft, eyes up. the board does the scared
  part for you."* (VOX-MONTRAY, teacher-warm, f121–288.)
- **P-019 (second half):** Montray mid-trick at the bowl lip (echo of his v1
  sheet): airborne, shirtless under the open jumpsuit top, dreads flying,
  board under his feet, cap STAYS ON (anchor — it does not fly off here;
  the intro's flying cap was a different moment). Kids watch from below,
  cheering (small figures, arms up). Rise f1–144 (twos), air f145–288
  (hold + hair/board still moving), land f289–384 (ONES for impact
  f289–336 = 48 drawings, twos after), roll away f385–480.
  Line [PH]: *"SEE?!"* (VOX-MONTRAY, bright, breathless, f337–384.)
- 48-dps budget: 960 drawings (konte: 240 fresh). Konte rate: twos, impact
  on ones.

## LAYER STACK (Studio Orange — separate, composited at the end)
| Layer | Content | Source / file |
|---|---|---|
| BG (P-018) | Skate park wide: bowl, graffiti wall, trees, city skyline, morning sky | `production/backgrounds/plates/ep01/102A/EP01_102A_BG_v002.png` (3840×1080, 2D_PAN) |
| BG (P-019) | Bowl lip, low angle, tall plate for pan-up/tilt-down | `production/backgrounds/plates/ep01/102B/EP01_102B_BG_v002.png` (1920×2160, 2D_PAN) |
| Character | Montray (dreads + short beard, Quickie Mart cap, lean skater build, big grin; white patched jumpsuit; pink board 2018 bowl photo) + 2 kids (simple, no locks) | Montray puppet (v3 polish pass approved ❤️, intro-confirmed). Board: pink board ref. |
| FX | Speed lines as a DRAWN layer on twos (travelling); dust on landing (ones beat); wheels SFX in post | FX layer, separate |
| Composite | P-018: Wide→MS, tracking pan right as he steps on (real move on a multiplane park BG with overscan). P-019: low angle, tracking the arc — pan up f1–240, tilt down f241–480. | Comp stage |

## CAMERAS
- **P-018 — CAM_102A_PAN_WIDE** (`locations/skate_park/cameras.json`):
  lens 28.0, loc [−3.0, −12.0, 1.5], rot [88.0°, 0°, −12.09°],
  target [0.0, 2.0, 1.0]. Wide → MS, tracking pan right.
- **P-019 — CAM_102B_LOW_TILT**: lens 24.0, loc [0.6, 1.8, −1.75],
  rot [−61.99°, 180.0°, −4.64°], target [0.0, −5.6, 2.2]. Low angle at
  the bowl lip; tall plate (1920×2160) gives the pan-up / tilt-down room.
- One horizon line per shot, shared by BG + character + props (skill rule).
  The bowl's curve is the horizon's problem — the BG plate carries it;
  the character is drawn to the plate's horizon, never to a guessed one.

## CAMERA PLAN (standing rule, owner 2026-11-14 ~11:50 CT)
- **P-018 — Wide→MS tracking pan right, lens 28.** The camera moves WITH
  him as he steps on — it tracks his motion, it does not pan past him.
  **Perspective type:** 2-point park (bowl + graffiti wall + skyline).
- **P-019 — LOW ANGLE, lens 24 — the wild angle in this cut.** Low-angle
  forced perspective (bowl curve + sky) makes the trick monumental: the
  camera pans UP f1–240 as he rises and tilts DOWN f241–480 as he lands.
  This is the Aeon Flux grammar in miniature — exaggerated/forced
  perspective, foreshortening on the airborne body, BG perspective
  matching the character's (the bowl arc is the shared vanishing curve).
- **Movement:** tracking pan (P-018) → pan-up/tilt-down (P-019). The tall
  102B plate (1920×2160) exists so the camera has room to travel.
- **Douga drawn TO this camera:** the rise/land arcs are drawn for the
  pan-up/tilt-down — the figure travels through the tall plate, the camera
  does not chase a flat drawing. The impact on ones (f289–336) lands on
  the tilt-down; the dust FX is drawn for the low angle (it billows UP
  into the sky half of the frame).
- **Angle-play option (flagged, not decided):** a 5-point fisheye on the
  V5 impact beat (f289–336) would push the landing further — the douga
  lane may test it, but the e-konte's low angle stands unless the test
  beats it own-eyes. No decision made here.

## BACKGROUND PLATES — OWN-EYES VERIFIED 2026-11-14 ~11:47 CT
- **102A preview:** bowl in the foreground, graffiti wall with tags (UNLV,
  DROP IN, LOVE, 808), trees, city skyline, blue sky. Wide→MS tracking
  plate, layout right. The concrete reads flat grey — the grade carries
  the morning light; the plate is the geometry, not the finish.
- **102B preview:** ~60% pale-cyan sky over the dark bowl curve. That is
  CORRECT for a low-angle pan-up plate (the camera pans up into sky as he
  rises) — but the sky is very empty: one small cloud, flat colour.
  FLAG: check at composite whether the sky needs cloud detail (the
  location bible lists clouds for the park). If it reads empty on the
  monitor, add a cloud layer at composite — do not repaint the plate.
- Both plates are Blender-set renders (clean, CG-flat). The anime read
  comes from the composite grade + character + FX.

## GATE
- Cap stays ON through the whole trick (anchor). Dreads fly, board stays
  under his feet, kids cheer from below (small figures, arms up).
- Landing impact on ones f289–336 is the action peak — 48 drawings for
  2 s. If the impact reads soft, the cut is not V5; say so and name what
  is missing (more impact drawings, dust FX, camera shake) — never ship
  it as V5.
- Safety check + own-eyes gate per cut. Stage to `cuts/ep01-scenes`,
  NO MERGE.
