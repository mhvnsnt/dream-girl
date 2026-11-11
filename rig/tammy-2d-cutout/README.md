# Tammy 2D cut-out rig (FR), v1

`tammy_cutout_FR_v1.blend` (0.5 MB, images packed) is built by `tools/rig/build_cutout_rig_2d.py`
from `rig/parts/tammy/FR/parts.json`.

- Collection `TAMMY_CUTOUT_FR` holds armature `CUT_TAMMY_FR` with 19 bones (root plus one per part).
- Each bone's head sits at the part pivot from the manifest.
- The hierarchy is Harmony/Animate style: root > torso > neck > head > hair, torso > upperarm > lowerarm > hand, torso > pelvis > thigh > shin > foot.
- There is one image plane per part, stacked in depth by the manifest z.
- Pose by rotating bones about the camera axis (the picture plane). The camera is at -Y.
- To link it into a shot: File > Link > `tammy_cutout_FR_v1.blend/Collection/TAMMY_CUTOUT_FR`, then Object > Library Override > Make.

Proof (looked at): `proofs/cutout_pose_check.jpg`.
- Rest pose: the parts re-assemble exactly at their pivots.
- Posed (L arm raised 95°, R elbow, head tilt, L leg step): everything follows the hierarchy.
- At 95° the shoulder shows thin seams, and the hip shows a seam on the stepping leg.

**Gaps:**
- No mouth or eye swaps on the 2D cut-out yet. The settei face is drawn in, and the kit mouths would double it unless the face is painted out by the owner. Face swaps live on the 3D rig and the existing cut001r GP puppet.
- Only FR is rigged. TQ, SD and BK are cut as full views but not split into parts.

Staging scale is 1.60 m figure height, **not canon** (the V4 height field is blank).
