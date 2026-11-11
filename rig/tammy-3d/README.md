# Tammy Fudo: 3D anime rig v2 (`tammy_rig_v2.blend`): production rig (WIP)

**v1 stays canon as in-universe artwork:** "Tammy's v1 self-model, in-universe artwork" (owner note,
2026-11-11; see `docs/CAST.md`). v2 is the production rig. **Honesty label: WIP, not yet production
anime quality.** See `proofs-v2/V4-CHECKLIST.md`.

## Rebuild v2
```
B=/workspace/dcc/blender-5.2.0-linux-x64/blender
$B -b --factory-startup -P tools/rig/build_tammy_rig_v2.py -- --out rig/tammy-3d/tammy_rig_v2.blend
$B -b --factory-startup -P tools/rig/v2/render_v2_proofs.py -- --blend rig/tammy-3d/tammy_rig_v2.blend --out rig/tammy-3d/proofs-v2   # turn,anim,wind (~12 min)
$B -b --factory-startup -P tools/rig/make_proof_boards.py -- --blend rig/tammy-3d/tammy_rig_v2.blend --out rig/tammy-3d/proofs-v2  # compare + IoU
python3 tools/rig/v2/v4_checklist_board.py
```
`render_v2_proofs.py -- ... --only anim --quick 1` gives a 4-frame physics check in about 90 s.

## What's in v2
- **Body:** MPFB 2.0.18, fitted to the base body of record `designs/tammy-basebody-OWNER-20261111.jpg`
  (adult, 31) by `tools/rig/v2/sheetfit.py`.
- **Hair:**
  - `tools/rig/v2/hair_chains.py`: clumps ray-cast-draped on the body, tapered tip strands,
    angel-ring highlight cards.
  - Physics: **Wiggle 2** spring bones (vendored, `third_party/blender-wiggle-2/`), colliding with
    `TAMMY_collider_body`.
  - `TAMMY_wind` wind field (strength 0 by default; key it per shot).
  - Bake: `bake_hair()` in `render_v2_proofs.py`. **Start sims from the rest pose.**
- **Materials:** `production/materials/` (chrome, silver, gem, leather, ink are in use).
  - All materials are driven by `CTRL_master["light_az"]` and `["light_el"]`.
- **Modular layers.** `CTRL_master` props, all driven to visibility:
  - `dg_outfit` (1 = V4 sweater set, 0 = none)
  - `dg_hair` (1)
  - `dg_bare_base` (0, off by default)
  - `dg_censor` (1 = steam, 2 = light bar, 3 = shadow shroud)
  - `dg_cover_chest`, `dg_cover_groin`, `dg_cover_rear`
- **Collections:**
  - `TAMMY_BODY__base_always_on`
  - `TAMMY_BASE_BODY_BARE__ADULT_off_by_default`
  - `TAMMY_WARDROBE_01__V4_sweater_dress_set`
  - `TAMMY_HAIR_01__V4_cobalt_sleek_sim`
  - `TAMMY_CENSOR__steam_lightbar_shroud`
- **Adding a garment:** follow the recipe in `arm["dg_layers"]`, with a shrinkwrap `DG_fit_outside_body`
  per garment. The build queue is `docs/TAMMY-3D-WARDROBE-INVENTORY.md`.
- **Bare base:** smooth MPFB anatomy. No extra anatomical detail has been modelled yet.

## v2 proofs (`proofs-v2/`)
- `compare_v4_sheet.jpg`
- `ortho_silhouette_check.jpg` + `silhouette_iou.json` (FR 0.854 / SD 0.825 / BK 0.864)
- `turnaround_8*.jpg`
- `hair_crops_shoulders_back.jpg`
- `test_headturn_blink_mouths_24fps_1280x720.mp4` (+ `_check_frames.jpg` and the timesheet)
- `test_wind_hair_24fps_1280x720.mp4` (+ check frames)
- `hair_penetration.json`
- `v4_checklist_crops.jpg` + `V4-CHECKLIST.md`

---

# Tammy Fudo: 3D anime rig v1 (`tammy_rig_v1.blend`)

A turnable 3D rig built to read as a 2D anime drawing from every angle, for compositing over the
2D painted background plates. It is built entirely by script from this repo, on Blender 5.2.0.

**Honesty label: STAND-IN quality v1.** It is a working, linkable rig on canon colours and kit, but
it is **not yet on-model to the V4 sheet**. See "Verdict / gaps" below and the proofs.

## Rebuild from a fresh clone (exact commands)
```bash
git clone https://github.com/mhvnsnt/dream-girl && cd dream-girl && git checkout rig/tammy-3d-anime
export BLENDER=/workspace/dcc/blender-5.2.0-linux-x64/blender      # any Blender 5.2.x
./tools/rig/setup_rig_toolchain.sh                                   # MPFB 2.0.18 (sha256-checked) + pillow/numpy/scipy
python3 tools/rig/make_face_atlases.py                               # owner kit pieces -> rig/tammy-3d/textures/*
python3 tools/rig/cut_sheet_parts.py rig/parts/specs/tammy_outfit2_turnaround.json
python3 tools/rig/cut_sheet_parts.py --import-kit tammy              # -> rig/parts/tammy/{FR,TQ,SD,BK,KIT}
$BLENDER -b --factory-startup -P tools/rig/build_tammy_rig.py        # -> rig/tammy-3d/tammy_rig_v1.blend (~3 MB, packed)
$BLENDER -b --factory-startup -P tools/rig/render_rig_proofs.py      # -> rig/tammy-3d/proofs/ (≈5 min on the box)
$BLENDER -b --factory-startup -P tools/rig/make_proof_boards.py      # -> ortho_silhouette_check.jpg, compare_v4_sheet.jpg
$BLENDER -b --factory-startup -P tools/rig/build_cutout_rig_2d.py -- --proof   # 2D cut-out rig (optional)
```
`--out <path>` on build_tammy_rig.py writes elsewhere. The build is deterministic.

## Link it into a shot (2D BG plate comp)
1. In the shot file, use File > Link and pick `rig/tammy-3d/tammy_rig_v1.blend/Collection/TAMMY_RIG`.
   Link it, don't append. Use a relative path.
2. Select the linked collection instance and run Object > Library Override > Make (in a script:
   `coll.override_hierarchy_create(scene, view_layer, do_fully_editable=True)`).
3. Point `TAMMY_rig` > pose bone `CTRL_view_aim` > Damped Track **target = the shot camera**.
   This drives the angle-correct hair and nose silhouette keys. Without a target they rest at front.
4. Animate the override. Move the character with **`CTRL_master`** (the clean root at the floor);
   nothing else sits above it.
5. Render in Eevee with view transform **Standard**. The toon shading is Emission, so plate
   lighting does not change it. Set the light per shot with `CTRL_master["light_az"]` and `["light_el"]`.

The file has no scene dependencies. Everything is in `TAMMY_RIG`, images are packed, and no
drivers point at a scene or camera by name. `render_rig_proofs.py` uses this exact link and
override route for every proof, so the proofs also show it links cleanly.

## Controls (armature `TAMMY_rig`)
| control | what it does |
|---|---|
| `CTRL_master` | root at the floor (moves the whole rig). Custom props: `ik_arm_L/R` (0 = FK, 1 = IK), `ik_leg_L/R` (default 1), `light_az`, `light_el` (deg), `shadow_threshold`, `face_shadow`, `outline_px`, `view_fix` (0-1), `earrings` (1 shows / 0 hides the V4 right-ear studs and cross) |
| `CTRL_face` | props `mouth` 0-6 = CLOSED, A, E, I, O, U, SMILE; `eyes` 0-5 = OPEN, HALF, CLOSED, HAPPY, SURPRISED, WINK; `brows` 0-2 = NEUTRAL, CONFIDENT, RAISED. These are swaps (key them with constant interpolation) |
| `CTRL_eye_look` | move it (±12 mm, limited) to slide both pupils |
| `CTRL_brow` | move it (±6 mm) to slide the brows up and down |
| `IK_hand.L/R`, `IK_foot.L/R`, `POLE_elbow.L/R`, `POLE_knee.L/R` | IK targets and poles (chain 4; pole angles were measured so the rest pose has no pop) |
| FK | the MPFB deform bones (`upperarm01.L`, `lowerarm01.L`, `wrist.L`, `spine01-05`, `neck01`, `head`, ...) |
| `CTRL_view_aim` / `MCH_head_fwd` | view-angle drivers for `DG_view_profile_bangs` and `DG_view_profile_nose` |

Rhubarb lip sync: `$BLENDER shot.blend -b -P tools/rig/rhubarb_to_keys.py -- line.tsv --twos --save`.
The mapping (A→CLOSED, B→I, C→E, D→A, E→O, F→U, G→I*, H→E*, X→CLOSED) is stored on the rig in
`dg_build`. *G (FV) and H (L) are **stand-ins**: the owner kit has no FV or L mouth.

Hidden collection `TAMMY_refs_ortho` holds the owner settei FR, SD and BK on ortho planes, plus
every cut FR part on a plane parented to its bone. To check a silhouette, enable the objects
(they are viewport-disabled). See `rig/parts/README.md`.

## How it reads 2D (research: `docs/production/RIG-3D-ANIME-RESEARCH.md`)
- **Xrd-style face and hair normals.** Custom normals are transferred from proxy ellipsoids, plus a
  `shade_bias` vertex attribute.
- **2-3 tone constant-step toon** against a rig-owned light, output as Emission.
- **Inverted-hull outlines.**
- **The face is the owner's drawings.** UV-offset sprite sheets carry mouths, eye sets and brows,
  with sliding pupils, plus the nose with septum ring, cross tattoo, face gems and igari blush.
  Nothing is AI-generated.
- **View-angle shape keys** for the bangs and nose in profile.
- **Animation on twos** (proof mp4).

## Canon checklist
| item | state |
|---|---|
| Skin-tone lock | warm brown lit/shadow/deep sampled from the V4 sheet. **No pale skin** |
| Blue hair | deep royal blue with lit, shadow and highlight bands, plus bangs |
| Nose piercing | septum ring and stud (from the kit nose piece) |
| Cross tattoo and face gems | her RIGHT side (screen-left on the front), as on V4 |
| Earrings | **EARRING LAW**: no hoops; only V4-visible right-ear studs and a cross dangle, toggled by `earrings`. The kit `head_front_bare` still shows hoops, so it is NOT used for ears |
| Chokers | spiked black band, a second band, bat wings and a pink heart |
| Dress | black off-shoulder knit with long sleeves (V4). The settei outfit 2 print is NOT modelled |
| Feet | bare. **NOT IN V4 FRAME**: no footwear is modelled (outfit 2 boots are a gap) |
| Height | 1.60 m **staging scale, not canon** (the V4 height is blank) |

## Proofs (`proofs/`, all looked at)
- `turnaround_8.jpg`, `turnaround_8_head.jpg`: 8 angles at 45°, body and head
- `mouth_chart.jpg`, `eye_chart.jpg`: every mouth, eye set, look direction and brow
- `test_headturn_blink_mouths_24fps.mp4`: 24 fps on twos (48 drawings over 96 frames), with a head turn, blink and mouth swaps. Its timing is in `test_headturn_timesheet.json` and `test_check_frames.jpg`
- `ortho_silhouette_check.jpg` and `silhouette_iou.json`: rig vs settei per view
- `compare_v4_sheet.jpg`: side by side with the V4 sheet of record

## Labels
- **DERIVED** (made by script from owner pieces): HAPPY eyes (blink flipped), SURPRISED (open ×1.15),
  the iris disc (measured colour and position), and the marks (cross, gems, blush as vector shapes
  at kit positions).
- **STAND-IN**: Rhubarb G and H; the body and topology are MPFB (CC0 assets), stylised.
- **NOT IN CANON / NOT IN V4 FRAME**: feet and footwear, nails (not modelled), height.

## Verdict / gaps (honest)
See the parent report and PR body. In short, it reads as a toon-shaded 3D character with canon
colours and the kit face from front, 3/4 and back. It is **not yet on-model to V4**:
- The face reads smaller and less expressive than the drawings.
- The profile face is flat.
- The back hair is a strand curtain.
- The proportions are only partly matched: ortho silhouette IoU is about 0.78 front and back, 0.70 side.

Open work:
- SDF face shadow
- GP Line Art on 5.2
- hair bones
- nails and footwear
- TQ, SD and BK part splits
- 2D cut-out face swaps
