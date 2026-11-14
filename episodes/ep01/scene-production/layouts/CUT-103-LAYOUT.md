# LAYOUT — CUT 103: Terico, the shop
E-konte §3, CUT 103 (P-020). 18 s / 432 f @24fps / 864 f @48fps.
Tier: **V4** (vinyl lift + talk + laugh; hand movement + expression change +
head back).
Status: OWED — CUT #3. Layout + background plates verified below; douga after
the production-line proof (001R) lands, cut by cut.

## THE CUT (e-konte §3)
Record shop / his hosting corner. Terico in plaid flannel, full beard, short
fade, heavyset build held in every line (belly, broad shoulders), holding a
vinyl up, talking to a customer (background character, back to camera).
Silver ingot REFINED on a chain. Warm stage-light beams from a small lamp.
He laughs — full, genuine, head back 5°.
- Vinyl lift f1–120; talk f121–312 (mouth library: happy phonemes); laugh
  f313–432 (head back, shoulders shake on twos).
- Line [PH]: *"this one? this one refines you. put it on, you'll hear it."*
  (VOX-TERICO, warm, round, slow, deliberate; laugh genuine, not forced;
  sincerity by slowing down. In f121–312, laugh f313–384.)
- Motto is NOT spoken here (it was the intro caption) — do not repeat it as
  dialogue. NO DRAG. DEFAULT likeness (v3 locked).
- 48-dps budget: 864 drawings (konte: 192 fresh). Konte rate: twos.

## LAYER STACK (Studio Orange — separate, composited at the end)
| Layer | Content | Source / file |
|---|---|---|
| BG-1 (far) | 4-tier record wall (≈900 individual spines — the Ito-density set), storefront window, posters | `production/backgrounds/plates/ep01/103/EP01_103_BG_v002.png` (2400×1080) |
| BG-2 (near) | Browsing bins with LPs, counter + register + arm lamp + turntable, near record crate (BOOK parallax) | `production/backgrounds/plates/ep01/103/EP01_103_BOOK_v002.png` |
| Character | Terico (heavyset, full thick beard, short fade, plaid flannel, silver ingot REFINED chain) + customer (back to camera, no likeness lock) | Terico puppet (sheet v3 locked, DEFAULT likeness). UPGRADED tier (10–20% more anime) is NOT used in EP1 — deferred (e-konte F-09). |
| FX | Warm lamp beams (light layer); vinyl crackle + glint on the vinyl tilt (ones for the glint if the cut stages one — e-konte stages the glint in 000C, not here; do not invent one) | FX layer, separate |
| Composite | MS, eye-level, slow drift left (BG record shelves parallax — BG-2 crate moves faster than BG-1 wall). | Comp stage |

## CAMERA
- **CAM_103_MS_DRIFT** (`locations/record_shop/cameras.json`): lens 30.0,
  loc [3.4, −0.1, 1.5], rot [88.16°, 0°, −11.13°], target [4.6, 6.0, 1.3].
- Shot: MS, eye-level, slow drift left. One horizon line per shot, shared
  by BG + character + props (skill rule) — the record shelves ARE the
  horizon's reference; the character stands to them.

## CAMERA PLAN (standing rule, owner 2026-11-14 ~11:50 CT)
- **Angle: MS eye-level — DELIBERATE.** A host talking to a customer is
  an eye-level conversation; the camera sits at the counter, not above
  it. The warmth is in the framing (he fills the MS, the shelves wrap
  behind him), not in a trick angle.
- **Lens:** 30mm (CAM_103_MS_DRIFT). **Perspective type:** 1-point —
  the record wall is the vanishing plane; the browsing bins and counter
  (BG-2) parallax against it as the camera drifts left. BG perspective
  and character perspective match.
- **Movement:** slow drift left across 432 f. The shelves travel behind
  him; the near record crate (BOOK) moves fastest — the drift is proved
  by parallax, never by a slide.
- **Per-beat camera:** vinyl lift f1–120 — the vinyl rises INTO the lamp
  light and the drift keeps the lamp in frame; talk f121–312 — the drift
  continues, shelves moving behind him; laugh f313–432 — the camera
  HOLDS while his head goes back 5° (the head moves, the camera does not
  chase it).
- **Douga drawn TO this camera:** the laugh is drawn for the MS framing
  (head back stays in frame, shoulders shake inside the drift). The vinyl
  is drawn for the lamp-light position the drift holds it in.
- **Angle-play option (flagged, not decided):** a slight LOW angle on the
  vinyl lift would make the vinyl monumental for the "this one refines
  you" beat — the douga lane may test it; the e-konte's eye-level MS
  stands unless the test beats it own-eyes.

## BACKGROUND PLATES — OWN-EYES VERIFIED 2026-11-14 ~11:47 CT
Preview read: `plates/ep01/103/EP01_103_preview.jpg`.
- **What is there:** 4-tier record wall with dense colourful spines (the
  Ito-density set — this plate reads closest to a painted anime BG of the
  four verified), browsing bins with LPs (blue/pink), counter + arm lamp
  right, speaker, pink rug. Warm lamp light. Matches the e-konte (record
  shelves parallax, warm stage-light beams from a small lamp).
- **Note:** the hosting-corner → small stage (speakers, mic, string lights,
  evening) is CUT 110, not this cut. This plate is the DAY shop. CUT 110
  needs its own plate (evening/stage TOD) — flagged in the inventory as
  owed; do not stretch this day plate into the evening stage.
- Plate is a Blender-set render; the anime read comes from the composite
  grade + character + FX.

## GATE
- Heavyset build held in every line (belly, broad shoulders) — slimming
  Terico is a defect, not a style choice (Body Fidelity).
- The laugh (f313–432, head back 5°, shoulders shake on twos) is the V4
  beat: expression change + head movement + hand holding the vinyl. If
  the laugh reads as a held grin, the cut is not V4.
- Safety check + own-eyes gate per cut. Stage to `cuts/ep01-scenes`,
  NO MERGE.
