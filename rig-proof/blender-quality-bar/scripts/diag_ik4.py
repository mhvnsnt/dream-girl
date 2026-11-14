"""DIAG-IK4 — test the IK goal placement formula (no render, no save).
Prints IK_hand.R bone.matrix_local (rest, armature space) and tests:
  loc = rest_rot.T @ (target - rest_head)
by setting the location directly, evaluating at f96, and printing the
resulting head position. Target = (-0.10, -0.95, 1.28) (the point pose).
If head lands within 0.01 of target, the formula is confirmed for build v3.
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
bone = pb["IK_hand.R"]
print("IK_hand.R bone.matrix_local (rest):")
for row in bone.bone.matrix_local:
    print("   ", [round(v, 3) for v in row])
rest_head = Vector(bone.bone.head)
print("rest head:", tuple(round(v, 3) for v in rest_head))
rest_rot = bone.bone.matrix_local.to_3x3()
target = Vector((-0.10, -0.95, 1.28))
loc = rest_rot.transposed() @ (target - rest_head)
print(f"FORMULA loc = rest_rot.T @ (target-rest_head) = {tuple(round(v,3) for v in loc)}")
bone.location = loc
bpy.context.scene.frame_set(96)
bpy.context.view_layer.update()
head = Vector(bone.head)
print(f"EVALUATED head at loc: {tuple(round(v,3) for v in head)} target {tuple(target)} "
      f"err={(head-target).length:.4f} m")
# also test the inverse formula variant for comparison
loc2 = rest_rot.inverted() @ (target - rest_head)
print(f"ALT loc (inverted, same as .T for pure rotation): {tuple(round(v,3) for v in loc2)}")
print("DIAG-IK4 DONE")
