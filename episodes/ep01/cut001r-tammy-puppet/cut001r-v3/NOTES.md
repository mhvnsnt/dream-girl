# CUT 001R v3 — Tammy turn + blink (4s, 96f @24fps, 940x2282 portrait)

## What v3 is
A rebuild of the CUT 001R scene composition in Blender (Grease Pencil overlay +
19-bone cutout rig, EEVEE). Tammy in her room, standing, head turn + blink +
weight-shift + sway. Real drawings with cel shading / line weight / volume per
her V4 sheet — NOT a PIL flat composite (rig-fork ruling).

## How v3 was built (successor lane, 2026-11-12)
The previous lane died without a CHECKPOINT.md. The successor reconstructed the
state, found the frame-0 render was broken (only fragments visible), and
diagnosed THREE bugs in build_v3.py:
1. It mapped the FULL 940x2282 canvas image onto small planes, squashing every
   piece (content landed compressed and misplaced).
2. Plane sizes/centers were v2 pivots, not the pieces' actual content bboxes.
3. sensor_fit AUTO on a portrait render made ortho_scale the VERTICAL extent
   (zoomed view).
Fix (build_v3b.py): all 16 pieces cropped to content bbox +4px pad
(crop_pieces.py, pieces_crop/), planes sized to the crop and centered at the
TRUE bbox center (1:1 mapping), sensor_fit='HORIZONTAL'. Same bones/overlay/
BG/camera otherwise.
Animation (anim_v3.py): head turn P_head local Z +5deg f0 -> 0deg f64 (axis
test proved local X and Z both give in-plane tilts; Z chosen), hair lag
(P_hair_back +8deg->0deg f70, P_hair_front +6deg->0deg f68), weight-shift
(P_pelvis +6px X + P_torso -1.2deg Z at f36, back to 0 at f64), gentle sway,
blink via hide_render swaps (d45 open f0-85, half f86-87 + f91-92, closed
f88-90, open f93-95).

## V2 rejection list — ALL 9 FIXED (lane gate, own-eyes, full-frame f95)
- Tablet: in her right hand, not torso-wide, not floating.
- Boots: ~head width, not 1.5x, on the rug.
- Poster: large + visible, upper-right.
- Window: upper-left, clear of her head.
- Left arm: connected, hand at hip with rings + coffin nails.
- Legs: correct length, knees read.
- Head: correct size vs body.
- Plant: real (leaves + terracotta pot), not a flat blob.
- Floor papers: full-size, bottom-right.

## Disclosed notes
- Tablet is large + tilted steeply (-15deg); top-right corner reaches the frame
  edge. In her hand (not floating), but the size/angle is the one thing to watch.
- Minor seams: head/neck junction, hair right edge (hard cut), right sleeve
  slight disconnect at the shoulder.
- Head turn is subtle (5deg tilt); blink is the clear motion beat.
- Likeness: Tammy V4 (blue hair, septum + lip piercing, choker w/ bat-wing
  heart pendant, black off-shoulder knit dress, thick body, warm brown skin
  held). Head/hair pieces are swappable for the PR #9 rig redo.

## Files
- dreamgirl_ep01_cut001r_v3.mp4 — 96f / 4.000s / 940x2282 / 24fps / h264
- cut001r_v3.blend — Blender 5.2.4 scene (19 bones, 16 image planes, BG plates)
- check-frames/ — 5 gate frames extracted from the assembled mp4
- build_v3b.py / anim_v3.py / crop_pieces.py — build + animation + crop scripts

## Gate
Lane gate PASS (with the tablet note disclosed). Parent re-gates full-frame
own-eyes before owner delivery. NO owner approval claimed.
