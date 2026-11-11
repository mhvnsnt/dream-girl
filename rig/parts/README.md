# rig/parts: sheet to parts (shared step for every character)

One repeatable step turns an owner sheet into named rig parts. The parts feed both the 2D
cut-out rig and the 3D rig's orthographic references.

```
owner sheet (designs/*.jpg|webp)
   │  rig/parts/specs/<char>_<sheet>.json      view boxes + per-part regions, pivots, parents, z
   ▼
tools/rig/cut_sheet_parts.py <spec>           (pillow + numpy + scipy, no AI, deterministic)
   1  background removal: paper colour measured on the view border, then a soft colour-distance
      matte (2 px rim). Thin sheet rules (floor line, frame) are cleared. The figure component is
      kept and labels drop out. Small interior holes become opaque; real gaps stay clear.
   2  <CHAR>_<VIEW>_full.png: the whole view, used as the ortho modelling reference.
   3  part split: capsule (limb along a bone), box, ellipse or colour class (blue hair),
      intersected with the matte. Each pixel goes to exactly ONE part (claim order hair, limbs,
      head, boxes; unclaimed pixels go to the nearest part).
   4  overlap padding: each part grows `overlap_pad_px` (6 px) into its PARENT so joints don't
      open when rotated.
   5  parts.json manifest: file, sheet bbox, pivot (sheet px and part-local px), parent, z, pad,
      pixel count, sha256, source sheet and its sha256.
   ▼
rig/parts/<char>/<VIEW>/   (VIEW = FR front, TQ 3/4, SD side, BK back, KIT face kit)
   ├─► tools/rig/build_cutout_rig_2d.py   2D cut-out rig: bones at the manifest pivots,
   │                                      Harmony/Animate peg hierarchy, image planes (rig/<char>-2d-cutout/)
   └─► tools/rig/ortho_refs.py            3D rig: TAMMY_refs_ortho collection, FR/SD/BK full planes
                                          scaled to the rig, and every FR part on a plane PARENTED TO
                                          ITS 3D BONE. tools/rig/make_proof_boards.py measures the
                                          silhouette IoU per view and the coverage per part.
```

Naming: `<CHAR>_<VIEW>_<part>.png`. `L`/`R` are the **character's** sides; on a front view,
her right is screen-left. Parts list (FR):

- head, neck, hair_front, hair_back
- torso, pelvis
- upperarm, lowerarm and hand (L and R)
- thigh, shin and foot (L and R)

The face kit (KIT) holds the existing owner kit pieces: eyes open/half/blink/wink, 3 brows,
mouths A/E/I/O/U/smirk/closed, head front, hair front/back.

## Tammy, current state
| view | source | state |
|---|---|---|
| FR | `designs/tammy-outfit2-turnaround-settei-OWNER-20261111.jpg` | **split into 18 parts** with pivots, pad 6 px |
| TQ / SD / BK | same sheet | **full-view cutouts only**; the part split is not specced yet (add the parts to the spec) |
| KIT | `designs/tammy-rigkit-baseheads-hair-OWNER-20261111.jpg` | 20 kit pieces **re-used, not re-cut** from `episodes/ep01/cut001r-tammy-puppet/pieces-v2/kit/` (build_kit.py) |

Checked before cutting (as asked):
- Commit `035179e` only touches `docs/CAST.md` (guy puppets ordered). It has no pieces.
- `episodes/ep01/cut001r-tammy-puppet/` holds `pieces/` (a colour-mask split of the full-body
  figure, `separate_pieces.py`) and `pieces-v2/kit` (the face kit). The face kit is re-used here.
  The body split there comes from a different figure, so FR was cut fresh from the outfit-2 settei.

Rebuild:
```
python3 tools/rig/cut_sheet_parts.py rig/parts/specs/tammy_outfit2_turnaround.json
python3 tools/rig/cut_sheet_parts.py --import-kit tammy
```
Known limits (v1):
- Part regions are hand-measured capsules and boxes in the spec, not automatic segmentation.
- Hair over the shoulders sits in `hair_back`.
- Rotations past ~60° show thin joint seams at the shoulder and hip. Harmony-style drawn joint
  caps would fix this.
