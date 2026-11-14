"""DIAG-IK3 — driver details for the arm IK influence + CTRL_master matrix.
Prints: for each driver on lowerarm02.R/L IK influence: expression, variable
name/type/targets. CTRL_master pose matrix (armature space) + its rest
matrix_local. Also computes the LOCAL offset that places IK_hand.R's head
at the desired world target (-0.10,-0.95,1.28) via parent-matrix math.
Inspect-only, never saves.
"""
import bpy
from mathutils import Vector

rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones
for d in rig.animation_data.drivers:
    if "IK_ik_arm" in d.data_path:
        print(f"DRIVER {d.data_path}: expr={d.driver.expression!r} type={d.driver.type}")
        for v in d.driver.variables:
            print(f"   VAR {v.name}: type={v.type}")
            for t in v.targets:
                print(f"      target id={t.id.name if t.id else None} "
                      f"data_path={t.data_path!r} bone={getattr(t, 'bone_target', None)!r} "
                      f"transform_type={getattr(t, 'transform_type', None)} transform_space={getattr(t, 'transform_space', None)}")
print("CUSTOM PROPS on rig:", {k: rig[k] for k in rig.keys() if not k.startswith("_")})

cm = pb["CTRL_master"]
print("CTRL_master matrix (pose, armature space):")
for row in cm.matrix:
    print("   ", [round(v, 3) for v in row])
print("CTRL_master matrix_local (rest, armature space):")
for row in cm.bone.matrix_local:
    print("   ", [round(v, 3) for v in row])

# placement math: head_pose = parent.matrix @ location  =>  location = parent.matrix^-1 @ target
target = Vector((-0.10, -0.95, 1.28))
loc = cm.matrix.inverted() @ target
print(f"TARGET {tuple(target)} -> IK_hand.R local offset {tuple(round(v,3) for v in loc)}")
print(f"CHECK: parent.matrix @ loc = {tuple(round(v,3) for v in (cm.matrix @ loc))}")
print("DIAG-IK3 DONE")
