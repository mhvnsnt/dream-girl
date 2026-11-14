"""DIAG-IK2 — evaluate the v2 build at f96 (no render, no save).
Prints: IK influence in the SAVED file; IK_hand.R constraints/drivers;
evaluated world positions at f96 of IK_hand.R head, wrist.R, lowerarm02.R
head/tail, shoulder (upperarm01.R head); and the same at f1 for comparison.
If the goal is at the point target but the forearm is at rest, the IK
solver itself isn't engaging. If the goal is still at rest, the location
keys/drivers are the problem.
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
for c in pb["lowerarm02.R"].constraints:
    print(f"CONSTRAINT lowerarm02.R: type={c.type} influence={getattr(c,'influence',None)} mute={getattr(c,'mute',None)}", flush=True)
print("IK_hand.R constraints:", [(c.type, c.name) for c in pb["IK_hand.R"].constraints], flush=True)
print("IK_hand.R drivers:", [d.data_path for d in rig.animation_data.drivers] if rig.animation_data else None, flush=True)
if rig.animation_data:
    for d in rig.animation_data.drivers:
        if "IK_hand" in d.data_path:
            print("DRIVER on IK_hand:", d.data_path, flush=True)

armw = rig.matrix_world
def wpos(bone, point='head'):
    b = pb[bone]
    v = b.head if point == 'head' else b.tail
    return tuple(round(x, 3) for x in (armw @ v))

for f in (1, 96):
    bpy.context.scene.frame_set(f)
    bpy.context.view_layer.update()
    print(f"FRAME {f}: IK_hand.R head={wpos('IK_hand.R')} loc={tuple(round(v,3) for v in pb['IK_hand.R'].location)} "
          f"wrist.R={wpos('wrist.R')} lowerarm02.R head={wpos('lowerarm02.R')} tail={wpos('lowerarm02.R','tail')} "
          f"upperarm01.R head={wpos('upperarm01.R')}", flush=True)
print("DIAG-IK2 DONE", flush=True)
