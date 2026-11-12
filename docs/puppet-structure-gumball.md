# Gumball Production Puppet — Structure Extracted from the Original XFL

Source of truth (owner's own production files, studied 2026-11-10):
`~/workspace/agent-ops/fla-puppets-program-2026-10-30/gumball/GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008.fla`
and its unzipped XFL tree `GB200_ORIGINAL_PUPPET_GUMBALL_VERSION_008_xfl/LIBRARY/` (56 library symbols, parsed mechanically with an XML parser — every number below is read from the files, not remembered).

Document properties (from `DOMDocument.xml` / parsed dump): stage **2730 × 1625**, **25 fps**, Adobe Flash Professional CS5.5, XFL 2.1.

---

## 1. One character = FOUR complete puppet symbols (the view-set system)

The library holds not one Gumball but four parallel builds of the same character, each a self-contained symbol with its own drawn pieces:

| Puppet symbol | View | Pieces |
|---|---|---|
| `GB200_GUMBALL_PUPPET_001` (folder `GB200_GB_ORIGINAL_PUPPET_V001`) | master ¾ view, fully poseable | 15 layers, 109 piece placements, 13 labeled poses |
| `GB200_ORIGINAL_PUPPET_FRONTVIEW_v001` | straight-on front | 10 layers, 9 pieces |
| `GB200_GUMBALL_FLOPPED_ORIGINAL_PUPPET_v001` | mirrored ¾ (other side) | 9 layers, 8 pieces |
| `GB200_GUMBALL_ORIGINAL_PUPPET_BACKVIEW_v001` | back | 8 layers, 7 pieces |

There is **no rotation in 3D and no auto-interpolation between views**: a "turn" is a cut (or a drawn in-between) to a different, separately-drawn puppet. Front and back puppets are almost static (1 keyframe, pieces set to `loop`) — they exist to be posed by moving whole pieces, not by an internal pose library. Only the master ¾ puppet carries the full pose system.

**Dream Girl consequence:** our Blender template mirrors this exactly — one armature, but FRONT and BACK are separate *art sets* (separate Grease Pencil drawings / material groups) swapped by a view control, not a 360° spin of one drawing. The turntable proof renders the same four canonical angles the Gumball system uses: front, ¾, side(flopped), back.

## 2. Master puppet (`GB200_GUMBALL_PUPPET_001`) — layer stack = draw order

Flash layers list top→bottom = front→back. The stack, with keyframe counts:

```
POSES_LABELS        (13 kf)  guide: pose names
GB200_GB_R_ARM_OL   (19)     right-arm OVERLAY variant
ROUGH_POSES         (18)     rough pose pass
GB200_GB_R_LEG_FRONT(16)     \
GB200_GB_L_LEG_FRONT(16)      > FRONT duplicates of limbs
GB200_GB_L_ARM_FRONT(27)     /
HIDE_NECK           (16)     utility: neck cover patch
GB200_GB_HEADCOMP_  (22)     head component (nested symbol)
GB200_GB_BODYCOMP   (16)     torso
GB200_GB_L_ARM_BEHIND(17)    left arm behind body
GB200_GB_L_LEG      (16)     \
GB200_GB_R_LEG      (16)      > base limbs
GB200_GB_R_ARM      (29)     /
GB200_GB_TAIL       (15)     tail, rearmost
```

Two structural tricks to copy:

1. **Front/behind limb duplicates.** Each limb exists twice: a base instance drawn *behind* the torso and a `*_FRONT` instance drawn *in front*. The animator keys whichever copy the pose needs. Z-order is solved with duplicate pieces, never by re-sorting layers mid-shot.
2. **The pose library lives on the timeline.** The 13 labels on `POSES_LABELS` — `GB002_STD_STAND_UP`, `GB200_STD_SOFA_SITING_001`, `GB200_STD_CHAIR_SITTING_001`, `GB200_STD_SAD_001`, `GB200_STD_BEND_LEGS_001`, `GB200_EXT_HAPPY`, `GB200_EXT_ANGRY`, `GB200_EXT_SUPER_CUTE`, `GB200__SQUASH`, `GB200_RUN`, `GB200_WALK`, `GB200_SCARED_POSE_V001` — are keyframes where *every* layer is re-posed at once (piece transforms + which frame of each child symbol shows). A pose = one labeled keyframe across all layers. This is precisely a Blender **Pose Library / Action Library**, which is how the template implements it.

## 3. Head component (`GB200_GB_HEADCOMP`) — 13 layers, nested swaps

```
LABELS_HEAD                 guide: expression/pose labels (15)
NOTES_FOR_SOI_GUMBALL_PEOPLE  production notes to the studio (SoI = Studio Soi)
GB200_GB_STD_MOUTH          the MOUTH symbol instance (see §4)
EYES_COMP_SEPARATED         (empty marker layer in this build)
EYEBROWNS                   (54 kf) brows drawn per-pose
CLEAN_EYES_LINES            (48) eye outlines
WHITE_MASK_01               (48) eye white, mask A
CLEAN_PUPILS                (50) pupils as their OWN layer
WHITE_MASK_02               (48) eye white, mask B
GB200_GB_STD_EYESCOMP       the EYES symbol instance (see §5)
GB200_GB_STD_HEAD           the HEAD shape symbol (see §6)
GB200_GB_STD_EAR2           far ear
GB200_GB_STD_EAR1           near ear
```

Head-comp pose labels (15): `STD_HEAD`, `EXAMPLE_EXP_SAD_001`, `EXTREME_ANGRY_001`, `EXTREME_ANGRY_LIPSYNCH_002`, `EXAMPLE_EXP_EXTREME_HAPPY`, `SQUASH_HEAD`, `GB200_EATING_HEAD_V001`, `GB200_CUTE_HEAD_V001`, `GB200_SCARED_FACE_V001`, `EXTREME_ANGRY_002`, `FORCE_SMILE_01/02`, `HEAD_STD_EYES_BIG_CHEEK`, `HEAD_BIG_CHEEK`, `GB200_EATING_CYCLE_WIP`.

Key conventions:

- **Eyes are a 3-piece sandwich**: outlines (`CLEAN_EYES_LINES`) / whites (`WHITE_MASK_01/02`, two masks for the two eyes) / pupils (`CLEAN_PUPILS`). Pupils move independently of the eye shape → look-direction without redrawing eyes. Blinks and eye-shape changes come from swapping the whole EYES symbol frame *and* the line/mask layers together (see the blink tweens, §5).
- **Mouth is placed by one instance whose `firstFrame` is keyed** — one mouth symbol, hundreds of mouths, chosen per keyframe (§4).
- Ears are separate symbols behind/in front of the head shape.

## 4. Mouth library (`GB200_GB_MOUTH`) — 444 frames, 133 labels

Layers: `LABEL_01`, `LABEL_02` (locked guide layers carrying the section labels and written instructions), `GB200_OL_CHEEK`, `GB200_MUZZEL` (muzzle), `GB200_MOUTH`, `Layer 3`.

The timeline is a **catalog divided into labeled sections** (label frame index + duration):

| Section label | Frames | Contents |
|---|---|---|
| `HAPPY_LIPSYNCH` | 0–16 | happy viseme set |
| `SAD_LIPSYNCH` | 17–36 | sad viseme set |
| `MOUTH_HOLD_POSE` | 37–78 | hold poses |
| `STD_EXTRA_MOUTH_FOR_LIPSYNCH` | 79–104 | extra standard mouths |
| `STD_LIPSYNCH_BIG_MOUTH_HAPPY` | 105–123 | big-mouth happy |
| `STD_LIPSYNCH_BIG_MOUTH_SAD` | 124–149 | big-mouth sad |
| `BIG_CHEEK_LIPSYNCH_HAPPY` | 150–166 | big-cheek happy |
| `BIG_CHEEK_LIPSYNCH_SAD_ANGRY` | 167–229 | big-cheek sad/angry |
| `CHEWING_CYCLE_(to use with eating head shape)` | 230–279 | eating cycle |

Inside a section, **every frame is individually labeled with its viseme**: `HAPPY_REST`, `HAPPY_B`, `HAPPY_ P,M`, `HAPPY_N,S`, `F`, `O_01`, `O_02`, `O_03`, `O,U,W`, `HAPPY_L_01`, … — the Preston-Blair-style phoneme set (rest, B, P/M, N/S, F, O, U/W, L) prefixed by the emotion family. The written note on the guide layer says it plainly: *"Mouth shapes for lipsynch / Mouth shapes that can be used for lipsynch and hold poses."*

**Swap mechanism (how an animator "clicks through mouths"):** the mouth instance in HEADCOMP is a graphic symbol with `loop="single frame"`; the animator keys its **`firstFrame`** property — frame 9 (REST) on one key, frame 17 on the next — and Flash displays exactly that frame of the library. No layer juggling. Our Blender equivalent (researched standard practice): one Grease Pencil "mouth library" drawing set whose visible frame is driven by a single integer custom property via a driver — one slider, same interaction.

## 5. Eyes library (`GB200_GB_EYESCOMP` / `GB200_GB_EYESCOMP_SYMBOL`) — 37–38 labels

Sections and frames include: `STD_EYES`, `CLOSED_EYES`, `STD_SPECIAL_EXPRESSIONS`, `BIG_CHEEK_STD_EYES_001`, `SPECIAL_POSE_EATING_CYCLE`, plus individually labeled eye states: `STANDARD_EYES_01`, `STD_EYES_04`, `eyes_Closed_HAPPY_01`, `Eyes_CLOSED_02`, `CLOSED_EYES_ANGRY_HOLD_01`, `EYES_CLOSED_SQUASH_01`, `EYES_CLOSED_SERIOUS_06`, `BLINK_01`, `BLINK_02`, `STD_SNEEKY_EYES_01/02`, `STD_SCARED_EYES_01`, and **animated blink examples** (`STD_HEAD_ANIMATED_BLINK_EXAMPLE_001`, `EXT_HEAD_ANIMATED_BLINK_SUPRISED/SCARED`).

`REF/EXTRAS/TWEEN_FOR_BLINK_and_eating_cycle/Tween 1–8.xml` are the blink **in-between shapes** — the blink is a short drawn morph (open → Tween shapes → closed), not a hard swap. Internal layer stack is the same sandwich as the head comp: `EYEBROWNS`, `CLEAN_EYES_LINES`, `WHITE_MASK_01`, `CLEAN_PUPILS`, `WHITE_MASK_02`.

## 6. Head shapes also swap (`GB200_GB_HEAD`)

The head base drawing is itself a 5-frame library: `STANDARD_HEAD`, `BIG_CHEEK_HEAD`, `BIG_CHEEK_HEAD_02`, `SQUASH_HEAD`, `Eating_head_01` (layers: `WHISKERS`, `HEAD_LINE`). Expression = base head shape + eyes frame + mouth frame + brows, all keyed together on the head-comp pose labels.

## 7. Pivots and placement (the numbers)

Every symbol instance carries a **transformation point (pivot) stored with the instance**, in the child symbol's local coordinates, plus a 2D matrix (usually pure translation; a/b/c/d empty = identity). Measured examples:

| Piece | Placement tx,ty | Pivot (local) | Reading |
|---|---|---|---|
| Mouth in HEADCOMP | ≈ (91.5, 131.25) | (40.2, 9.0) | pivot at top-center of the mouth drawing |
| L_ARM in PUPPET_001 | (−103.55, −37.4) | (13.0, 8.25) | pivot at the shoulder end of the arm drawing |
| L_LEG in PUPPET_001 | (−124.5, 66.4) | (10.55, 3.35) | pivot at the hip end |
| R_LEG in PUPPET_001 | (−157.15, 61.2) | (25.5, 4.25) | pivot at the hip end |
| FRONTVIEW head comp | (−404.25, −478.75) | (212.2, 426.55) | pivot ≈ neck/base of head |
| FRONTVIEW body | (−183.85, −98.5) | (36.8, 61.7) | pivot near top-center of torso |
| BACKVIEW head comp | (392.85, −129.6) | (72.85, 194.1) | neck/base again |

Rules this proves: **(a)** art is drawn in its own local space with the joint at a known, small offset from the drawing's origin — the pivot is a property of the *piece*, recorded once and reused by every placement; **(b)** limbs pivot at the joint they rotate around (shoulder, hip), the mouth pivots at its anchor point on the face, the head pivots at the neck; **(c)** the same piece is re-placed at many keyframes with different `firstFrame` values and near-identical transforms — placement is stable, *selection* is what animates.

## 8. Naming conventions (verbatim from the files)

- Prefix: `GB200_` = show code (`GB`) + season/block (`200`). Character code `GB` repeated inside piece names.
- Pieces: ALL-CAPS with underscores — `GB200_GB_L_ARM`, `GB200_GB_FRONTVIEW_MOUTH`.
- Component suffix: `HEADCOMP`, `BODYCOMP`, `EYESCOMP` for nested assemblies.
- `STD_` = standard set, `EXT_`/`EXTREME_` = extreme expression set, `OL_` = overlay, `FRONT`/`BEHIND` suffixes for z-order duplicates.
- Version suffix `_v001` / `_V001` on every released symbol.
- Guide layers named `LABEL_01`, `POSES_LABELS`, `LABELS_HEAD`; utility layer `HIDE_NECK`.
- Library folders mirror the symbol paths (`GB200_GB_ORIGINAL_PUPPET_V001/GB200_GB_HEADCOMP/…`); `PROPS/` and `REF/` (templates, blink tweens) are siblings of the character folders.

## 9. What we deliberately do NOT copy

- Flash's per-keyframe whole-timeline re-posing (109 placements hand-keyed per pose) — Blender pose libraries store bone transforms instead, same idea, less labor.
- 25 fps XFL timelines and Flash's vector model — we work in Blender at the show's chosen frame rate with Grease Pencil.
- The exact Gumball art — structure only. (The proof puppet in this lane, however, *is* validated against these files; see CHECKPOINT for the art-source decision.)
