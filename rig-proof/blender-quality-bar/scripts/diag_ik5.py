"""DIAG-IK5 — verify BOTH fixes together (no render, no save):
  (a) CTRL_master['ik_arm_R']=1.0 drives the IK influence to 1.0.
  (b) loc = rest_rot.T @ (target - rest_head_pose) places the goal head
      at the world target. rest_head_pose measured = (-0.523,-0.25,0.89);
      rest_rot = bone.matrix_local 3x3 (verified against the v2 data point:
      rest_rot @ (0.423,-0.70,0.39) == (-0.017,0.39,0.818) exactly).
  Order matters: frame_set FIRST, then set values, then update (frame_set
  re-applies fcurves and would overwrite direct sets).
  Target (within reach): (-0.12,-0.68,1.30); shoulder (-0.103,-0.048,1.197);
  arm length 0.682 -> dist 0.640, elbow keeps a soft bend.
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
bone = pb["IK_hand.R"]
rest_head = Vector((-0.523, -0.25, 0.89))
rest_rot = bone.bone.matrix_local.to_3x3()
target = Vector((-0.12, -0.68, 1.30))
loc = rest_rot.transposed() @ (target - rest_head)
print(f"loc for target {tuple(target)}: {tuple(round(v,3) for v in loc)}", flush=True)

bpy.context.scene.frame_set(1)
pb["CTRL_master"]["ik_arm_R"] = 1.0
bone.location = loc
bpy.context.view_layer.update()
print("influence now:", [c.influence for c in pb["lowerarm02.R"].constraints if c.type == 'IK'], flush=True)
print(f"goal head: {tuple(round(v,3) for v in bone.head)} target {tuple(target)} "
      f"err={(Vector(bone.head)-target).length:.4f} m", flush=True)
print(f"wrist.R: {tuple(round(v,3) for v in pb['wrist.R'].head)}", flush=True)
print(f"lowerarm02.R head {tuple(round(v,3) for v in pb['lowerarm02.R'].head)} "
      f"tail {tuple(round(v,3) for v in pb['lowerarm02.R'].tail)}", flush=True)
print(f"upperarm01.R head {tuple(round(v,3) for v in pb['upperarm01.R'].head)}", flush=True)
print("DIAG-IK5 DONE", flush=True)
