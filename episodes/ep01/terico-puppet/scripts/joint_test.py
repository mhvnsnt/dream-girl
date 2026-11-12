#!/usr/bin/env python3
"""Terico puppet — joint test.

Opens DG_TERICO_PUPPET.blend, rotates limb bones to stress the seams,
renders each pose at 50% scale. The worst gap at elbow/knee/shoulder is
then measured by eye from the joint-region crops (see CHECKPOINT).

Run:
  blender -b DG_TERICO_PUPPET.blend --factory-startup \
      --python scripts/joint_test.py -- proofs/joint_test
"""
import bpy, math, os, sys
from mathutils import Euler as _Euler

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
OUT = argv[0] if argv else "proofs/joint_test"
os.makedirs(OUT, exist_ok=True)
sc = bpy.context.scene
sc.render.resolution_percentage = 50
rig = bpy.data.objects["RIG"]
root = bpy.data.objects["PUPPET"]
# The template rig carries a POSES_LIBRARY action: on every scene
# evaluation it restores the keyframed pose, stomping manual bone
# rotations (the first joint-test run rendered 4x pixel-identical to the
# unposed frame). Unlink it for this test — the blend is never saved,
# so the library is untouched on disk.
if rig.animation_data and rig.animation_data.action:
    print("JOINT TEST: unlinking action", rig.animation_data.action.name, flush=True)
    rig.animation_data.action = None

def prop(bone, name, val):
    rig.pose.bones[bone][name] = val

def render(name):
    bpy.context.view_layer.update()
    sc.render.filepath = os.path.join(OUT, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("RENDERED", name)

def reset():
    root.rotation_euler = (0, 0, 0)
    prop("CTRL_VIEW", "VIEW", 0)
    prop("CTRL_MOUTH", "MOUTH", 1)
    prop("CTRL_EYES", "EYES", 0)
    rig.pose.bones["CTRL_GAZE"].location = (0, 0, 0)
    sc.frame_set(1)
    # zero the limb bones (pose library may have keyed them)
    for b in ("arm_upper.L", "arm_fore.L", "arm_upper.R", "arm_fore.R",
              "leg_thigh.L", "leg_shin.L", "leg_thigh.R", "leg_shin.R"):
        if b in rig.pose.bones:
            _pb = rig.pose.bones[b]
            if _pb.rotation_mode == 'QUATERNION':
                _pb.rotation_quaternion = (1.0, 0.0, 0.0, 0.0)
            else:
                _pb.rotation_euler = (0, 0, 0)

# bone names in the template rig: arm_upper.L / arm_fore.L / leg_thigh.L / leg_shin.L
LIMB = {}
for pb in rig.pose.bones:
    n = pb.name
    if n.startswith(("arm_", "leg_")):
        LIMB[n] = n
print("LIMB BONES:", sorted(LIMB))

def rot(name, xyz):
    # Leg bones use QUATERNION rotation mode: setting rotation_euler on
    # them is a no-op (proved by probe 2026-11-12: leg_shin/leg_thigh are
    # QUATERNION, arm bones are XYZ). Convert through Euler.
    if name in rig.pose.bones:
        _pb = rig.pose.bones[name]
        if _pb.rotation_mode == 'QUATERNION':
            _pb.rotation_quaternion = _Euler(xyz, 'XYZ').to_quaternion()
        else:
            _pb.rotation_euler = xyz
        return True
    print("MISSING BONE", name)
    return False

# --- arm raise 45 deg (shoulder swing + elbow bend, in-plane Z) ---
reset()
rot("arm_upper.L", (0, 0, math.radians(45)))
rot("arm_fore.L", (0, 0, math.radians(30)))
render("joint_arm45_L")

# --- arm raise 90 deg ---
reset()
rot("arm_upper.L", (0, 0, math.radians(90)))
rot("arm_fore.L", (0, 0, math.radians(45)))
render("joint_arm90_L")

# --- knee bend 45 deg (anatomical X axis: shin swings back) ---
reset()
rot("leg_shin.L", (math.radians(-45), 0, 0))
render("joint_leg45_L")

# --- knee bend 90 deg ---
reset()
rot("leg_shin.L", (math.radians(-90), 0, 0))
render("joint_leg90_L")
print("JOINT TEST DONE ->", OUT)
