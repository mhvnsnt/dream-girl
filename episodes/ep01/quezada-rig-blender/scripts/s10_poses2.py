"""S10 POSE PROOFS v2 — point (signature), turn, fight stance.
Arm IK was REMOVED (the rest-pose spike); the arms are FK. To place a
hand precisely, this script uses an IK-BAKE helper: it adds a temporary
IK constraint, sets the target, applies the visual transform to the
shoulder/elbow (baking the IK solution into FK), then deletes the IK.
Legs still use the real leg IK (clean, 1.4mm). Renders only, no video.
Does NOT save (the blend stays the S09 gated rest pose, FK arms).
"""
import os
import math
import bpy
from mathutils import Vector

WD = os.path.expanduser("~/workspace/_quezada-rig-blender-20261112")
BLEND = os.path.join(WD, "rig", "quezada_s09_rig.blend")
bpy.ops.wm.open_mainfile(filepath=BLEND)
bpy.context.preferences.edit.use_global_undo = False

arm = bpy.context.scene.objects["RIG_Quezada"]
scene = bpy.context.scene
scene.render.engine = "BLENDER_WORKBENCH"
scene.display.shading.light = "STUDIO"
scene.display.shading.color_type = "TEXTURE"
scene.display.shading.show_cavity = True
scene.display.shading.cavity_type = "BOTH"
scene.display.shading.show_backface_culling = True
scene.render.resolution_x = 640
scene.render.resolution_y = 640


def look_at_cam(name, loc, target, ortho_scale=None):
    cam = bpy.data.objects.get(name)
    if not cam:
        cd = bpy.data.cameras.new(name)
        cam = bpy.data.objects.new(name, cd)
        bpy.context.scene.collection.objects.link(cam)
    cam.location = loc
    d = Vector(target) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    if ortho_scale:
        cam.data.type = "ORTHO"
        cam.data.ortho_scale = ortho_scale
    return cam


def set_ik_target(bone_name, world_pos):
    pb = arm.pose.bones[bone_name]
    rest_head = arm.data.bones[bone_name].head_local
    rest_rot = arm.data.bones[bone_name].matrix_local.to_quaternion()
    pb.location = rest_rot.inverted() @ (Vector(world_pos) - rest_head)


def set_fk_rot(bone_name, euler):
    pb = arm.pose.bones[bone_name]
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = euler


def clear_pose():
    # reset EVERYTHING, including bones left in QUATERNION mode by a
    # previous bake (setting rotation_euler alone does NOT reset a bone
    # whose rotation_mode is QUATERNION — that was contaminating poses).
    for pb in arm.pose.bones:
        pb.location = (0, 0, 0)
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0, 0, 0)
        pb.rotation_quaternion = (1, 0, 0, 0)
        pb.scale = (1, 1, 1)
    bpy.context.view_layer.update()


def bake_arm_to(side, hand_target):
    """Place an arm's hand at a world target with FK: add a temporary IK
    constraint, solve, bake the IK solution into the shoulder/elbow FK
    rotations (via the evaluated matrices), delete the IK.
    side: 'L' or 'R' (the bone name uses lowercase)."""
    from mathutils import Matrix
    s = side.lower()
    elbow = arm.pose.bones[f"joint-{s}-elbow"]
    shoulder = arm.pose.bones[f"joint-{s}-shoulder"]
    con = elbow.constraints.new("IK")
    con.target = arm
    con.subtarget = f"IK_Hand_{side}"
    con.pole_target = arm
    con.pole_subtarget = f"Pole_Elbow_{side}"
    con.chain_count = 2
    con.pole_angle = math.radians(90)
    set_ik_target(f"IK_Hand_{side}", hand_target)
    bpy.context.view_layer.update()
    # bake: for each chain bone, M_basis = M_rest_rel^-1 @ M_parent_eval^-1
    # @ M_eval, then set that as the pose bone's local rotation/location.
    deps = bpy.context.evaluated_depsgraph_get()
    ev_arm = arm.evaluated_get(deps)
    for bname in (f"joint-{s}-shoulder", f"joint-{s}-elbow"):
        bone = arm.data.bones[bname]
        M_eval = ev_arm.pose.bones[bname].matrix
        M_rest = bone.matrix_local
        parent = bone.parent
        if parent is None:
            M_parent_rest = Matrix.Identity(4)
            M_parent_eval = Matrix.Identity(4)
        else:
            M_parent_rest = parent.matrix_local
            M_parent_eval = ev_arm.pose.bones[parent.name].matrix
        M_rest_rel = M_parent_rest.inverted() @ M_rest
        M_basis = M_rest_rel.inverted() @ M_parent_eval.inverted() @ M_eval
        pb = arm.pose.bones[bname]
        pb.rotation_mode = "QUATERNION"
        pb.rotation_quaternion = M_basis.to_quaternion()
        pb.location = M_basis.translation
    elbow.constraints.remove(con)
    bpy.context.view_layer.update()
    print(f"S10BAKE arm {side} baked to {hand_target}", flush=True)


def render_to(path, cam_name):
    scene.camera = scene.objects[cam_name]
    scene.render.filepath = path
    bpy.ops.render.render(write_still=True)


# ---------- POSE 1: POINT (signature) ----------
clear_pose()
bake_arm_to("R", (-0.35, -0.90, 1.50))   # right arm extended forward
set_ik_target("IK_Foot_L", (0.22, -0.25, 0.0))   # left foot slightly forward
set_fk_rot("joint-head", (0.0, -0.25, 0.0))      # head turns toward the point
set_fk_rot("joint-spine-2", (0.05, 0.0, 0.0))    # slight forward lean
# fingers: index (finger-2) stays extended; middle/ring/pinky curl
# (-0.6/segment, a firm curl); thumb tucks.
for seg in (1, 2, 3, 4):
    for f in (3, 4, 5):
        set_fk_rot(f"joint-r-finger-{f}-{seg}", (-0.6, 0, 0))
    set_fk_rot(f"joint-r-finger-1-{seg}", (-0.3, 0, 0))
bpy.context.view_layer.update()
look_at_cam("CamFullFront", (0, -3.0, 0.95), (0, 0, 0.9), 2.0)
render_to(os.path.join(WD, "renders", "s10v2_point_full_raw.png"), "CamFullFront")
# hand close-up from the SIDE (so the pointing finger reads, not foreshortened)
# wider ortho (1.0m) so the hand stays in frame even if the bake lands it
# slightly off the target
look_at_cam("CamHandSide", (-1.10, -0.90, 1.50), (-0.35, -0.90, 1.50), 1.0)
render_to(os.path.join(WD, "renders", "s10v2_point_hand_raw.png"), "CamHandSide")
print("S10V2 rendered point (full + hand side)", flush=True)

# ---------- POSE 2: TURN ----------
# Rotate ONLY the pelvis — the whole upper body (spine, chest, arms)
# turns as a rigid unit, so the tee does not twist and tear. (Rotating
# the spine on top of the pelvis twisted the torso and tore the tee at
# the chest/shoulder in v2.)
clear_pose()
set_fk_rot("joint-pelvis", (0.0, 0.6, 0.0))       # body turned 34deg
set_fk_rot("joint-head", (0.0, -0.3, 0.0))        # head counter-turns to camera
bpy.context.view_layer.update()
render_to(os.path.join(WD, "renders", "s10v2_turn_full_raw.png"), "CamFullFront")
print("S10V2 rendered turn", flush=True)

# ---------- POSE 3: FIGHT STANCE (standing guard) ----------
# The crouch (pelvis-lowering) is DROPPED: the pelvis location did not
# lower the body in the v2 attempts and the wide stagger tore the pants
# at the crotch. A standing guard with a slight stagger still proves the
# rig poses (arms up, feet planted, spine leaning). The crouch is a
# follow-up (it needs the pelvis-location axis verified in isolation).
# ORDER: bake the arms FIRST (like the point pose, which works), then the
# spine lean and leg IK.
clear_pose()
# guard hands — UP near the chin (z~1.55) and close to the body
# (y~-0.35), NOT at chest height in front (the v2 targets z=1.40 /
# y=-0.45 described a forward reach, not a guard — the arms extended
# straight instead of bending). The character faces -Y, so his LEFT hand
# is at +X and his RIGHT hand at -X.
bake_arm_to("L", (0.25, -0.35, 1.55))   # left guard up (left side, +X)
bake_arm_to("R", (-0.25, -0.35, 1.50))  # right guard up (right side, -X)
set_fk_rot("joint-spine-2", (0.10, 0.0, 0.0))      # forward lean
set_fk_rot("joint-head", (0.0, 0.0, 0.0))
# staggered feet, ON the ground, closer together (less crotch strain)
set_ik_target("IK_Foot_L", (0.20, -0.25, 0.0))    # left foot forward
set_ik_target("IK_Foot_R", (-0.20, 0.10, 0.0))    # right foot back
bpy.context.view_layer.update()
render_to(os.path.join(WD, "renders", "s10v2_fight_full_raw.png"), "CamFullFront")
print("S10V2 rendered fight stance", flush=True)
print("S10V2 POSES done", flush=True)
