"""BUILD the 168f @48fps proof clip on the COPY, then SAVE the copy.
Timing (48fps, per CHECKPOINT + §0b/§5):
  f1-48   V3 base/anticipation: breathing slow inhale, talking beats
          (head-nod/brow/gaze), hair wind gentle, head 3/4 away, tilt begins.
  f48-96  ACTION: head completes turn to camera, R arm arcs to point,
          point LANDS f96.
  f96-168 HELD BEAT (V4/V5 proof): body holds, point held; ONLY gaze
          micro-drift, breath slow exhale, hair decay + wind wobble + noise.
Verified facts baked in (probe/rig-check/diag logs):
  - head euler: X=pitch, Y=yaw, Z=roll (probe_axes.png read own-eyes).
  - IK_hand.R rest head (-0.523,-0.250,0.890); IK chain 4, pole POLE_elbow.R.
  - F-Curve Noise verified: scale 6.0, strength 0.012, phase 3.0, depth 1,
    blend ADD, range 1-168 (probe_axes.log).
  - Set: Emission materials + flipped winding + sc.collection link
    (diag5: Principled renders near-black here; world bg renders white;
    Emission pink reads (247,221,229); timing_f1.png has 0 white pixels).
  - Rig gate PASS: transforms identity, rest pose clean, no degenerate
    bones, body 0 zero-weight verts, bend test REAL (0.058-0.114m).
  - Subsurf: max ONE L1 per object (gate finding; two = 16x, slow/OOM).
  - HONEST CAN'T (disclosed, not faked): no talking mouth, no blink —
    painted-texture face, no mouth shape keys, no jaw/lid bones.
Run (solo, RAM free):
  xvfb-run -a env -u PYTHONPATH <blender> -b --factory-startup tammy_proof_clip.blend --python scripts/build_clip.py
SAVES tammy_proof_clip.blend (the COPY only).
"""
import bpy, math, mathutils, re
from mathutils import Vector

W = "/home/hatch/workspace/_blender-quality-bar-proof-20261114"
sc = bpy.context.scene
rig = bpy.data.objects["TAMMY_rig"]
pb = rig.pose.bones

# ---------------------------------------------------------------- setup
# IK FIX (diag_ik2/ik3/ik5, 2026-11-14 ~18:25-18:45 CT): the base rig's IK
# is driven by a custom property, NOT by the constraint value:
#   driver: lowerarm02.R constraints["IK_ik_arm_R"].influence = v
#   var v = pose.bones["CTRL_master"]["ik_arm_R"]  (0 = FK, 1 = IK)
# Setting c.influence directly gets stomped by the driver on evaluation.
# The designed switch is the property — set it on the COPY only.
# L arm stays FK (ik_arm_L left at 0; its goal stays at rest).
pb["CTRL_master"]["ik_arm_R"] = 1.0
print("IK-ENABLE via property: CTRL_master['ik_arm_R'] = 1.0 (driver -> influence 1.0)", flush=True)
for name in ("TAMMY_head_normal_proxy", "TAMMY_hair_normal_proxy",
             "WGT_box", "WGT_circle", "WGT_master"):
    o = bpy.data.objects.get(name)
    if o:
        o.hide_render = True
        o.hide_viewport = True

for o in bpy.data.objects:
    subs = [m for m in o.modifiers if m.type == 'SUBSURF']
    for m in subs[1:]:
        m.render_levels = 0
        m.levels = 0
    if subs:
        subs[0].render_levels = 1
        subs[0].levels = 1
print("SETUP subsurf capped one L1 per object", flush=True)

sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = 960
sc.render.resolution_y = 540
sc.render.resolution_percentage = 100
sc.render.fps = 48
sc.frame_start = 1
sc.frame_end = 168
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.eevee.taa_render_samples = 2
sc.eevee.use_shadows = False

w = bpy.data.worlds.new("PROOF_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.42, 0.46, 1.0)
bg.inputs["Strength"].default_value = 0.6
sc.world = w

def emission_mat(name, color, strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*color, 1.0)
    em.inputs["Strength"].default_value = strength
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m

def plane(name, verts, mat):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], [(0, 3, 2, 1)])  # flipped winding: faces camera
    me.update()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.data.materials.append(mat)
    return o

plane("PROOF_floor",
      [(-5, -5, 0), (5, -5, 0), (5, 5, 0), (-5, 5, 0)],
      emission_mat("PROOF_floor_mat", (0.42, 0.30, 0.36), 0.85))
plane("PROOF_wall_back",
      [(-5, 1.2, 0), (5, 1.2, 0), (5, 1.2, 5), (-5, 1.2, 5)],
      emission_mat("PROOF_wall_mat", (0.93, 0.72, 0.78), 1.0))
plane("PROOF_wall_side",
      [(-2.0, -5, 0), (-2.0, 1.2, 0), (-2.0, 1.2, 5), (-2.0, -5, 5)],
      emission_mat("PROOF_wall_side_mat", (0.85, 0.62, 0.70), 1.0))
print("SETUP room corner built (Emission, flipped winding, sc.collection)", flush=True)

cam_data = bpy.data.cameras.new("PROOF_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("PROOF_cam", cam_data)
sc.collection.objects.link(cam)
cam.location = (0.0, -3.1, 1.25)
target = Vector((0.0, 0.0, 0.85))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
print("SETUP camera (0,-3.1,1.25) target (0,0,0.85) lens 40", flush=True)

# ---------------------------------------------------------------- key helpers
def set_rot(bone, frame, x, y, z):
    b = pb[bone]
    b.rotation_mode = "XYZ"
    b.rotation_euler = (x, y, z)
    b.keyframe_insert(data_path="rotation_euler", frame=frame)

def set_loc(bone, frame, x, y, z):
    b = pb[bone]
    b.location = (x, y, z)
    b.keyframe_insert(data_path="location", frame=frame)

def lerp_keys(keys, f):
    """keys: sorted [(frame, value)] -> linearly interpolated value at f."""
    if f <= keys[0][0]:
        return keys[0][1]
    if f >= keys[-1][0]:
        return keys[-1][1]
    for (f0, v0), (f1, v1) in zip(keys, keys[1:]):
        if f0 <= f <= f1:
            t = (f - f0) / (f1 - f0)
            return v0 + (v1 - v0) * t
    return keys[-1][1]

# ---------------------------------------------------------------- HEAD (X=pitch, Y=yaw, Z=roll)
HEAD = [(1, (0.05, -0.42, 0.06)), (8, (0.09, -0.42, 0.06)),
        (16, (0.05, -0.42, 0.06)), (20, (0.05, -0.40, 0.07)),
        (28, (0.05, -0.42, 0.06)), (32, (0.09, -0.41, 0.06)),
        (40, (0.05, -0.42, 0.06)), (48, (0.03, -0.30, 0.12)),
        (60, (0.02, -0.18, 0.11)), (72, (0.01, -0.08, 0.10)),
        (84, (0.00, -0.02, 0.10)), (96, (0.00, 0.00, 0.10)),
        (104, (0.005, 0.01, 0.10)), (120, (0.00, 0.005, 0.10)),
        (144, (0.01, -0.01, 0.095)), (168, (0.00, 0.00, 0.10))]
for f, (x, y, z) in HEAD:
    set_rot("head", f, x, y, z)
# neck follows 25% of the head turn (natural, no puppet snap)
for f, (x, y, z) in HEAD:
    if f in (1, 48, 96, 168):
        set_rot("neck01", f, x * 0.25, y * 0.25, z * 0.25)
print("KEYED head + neck01", flush=True)

# ---------------------------------------------------------------- BREATH (spine02/spine03 X: inhale f1-48, exhale f96-168)
BREATH = [(1, 0.0), (24, 0.012), (48, 0.02), (96, 0.01), (132, 0.0), (168, -0.005)]
for f, v in BREATH:
    set_rot("spine02", f, v, 0.0, 0.0)
    set_rot("spine03", f, v * 0.5, 0.0, 0.0)
print("KEYED breath spine02/spine03", flush=True)

# ---------------------------------------------------------------- BROW + GAZE (small location keys; verify on test frames)
BROW = [(1, 0.0), (8, 0.004), (16, 0.0), (20, 0.005), (28, 0.0),
        (48, 0.003), (96, 0.002), (168, 0.001)]
for f, v in BROW:
    set_loc("CTRL_brow", f, 0.0, 0.0, v)
GAZE = [(1, (0.006, 0.0, -0.002)), (20, (-0.004, 0.0, 0.001)),
        (48, (0.0, 0.0, 0.0)), (96, (0.0, 0.0, 0.0)),
        (120, (0.003, 0.0, 0.001)), (144, (-0.003, 0.0, -0.001)),
        (168, (0.0, 0.0, 0.0))]
for f, (x, y, z) in GAZE:
    set_loc("CTRL_eye_look", f, x, y, z)
print("KEYED CTRL_brow + CTRL_eye_look", flush=True)

# ---------------------------------------------------------------- POINT (IK_hand.R, arc: rest -> mid-arc -> LAND f96 -> hold)
# IK GOAL PLACEMENT (diag_ik5 verified, err 0.0006m): the goal bone's
# location is expressed in its REST-ROTATED local space, NOT armature space:
#   head_pose = rest_head + rest_rot @ loc
#   => loc = rest_rot.T @ (world_target - rest_head)
# rest_head (-0.523,-0.25,0.89) measured at f1; rest_rot = bone.matrix_local 3x3.
# REACH CHECK: shoulder (-0.103,-0.048,1.197); arm length 0.682m. The v2
# target (-0.10,-0.95,1.28) was 0.906m away — OUT OF REACH (arm would lock
# straight). v3 point target (-0.12,-0.68,1.30) is 0.640m away — elbow keeps
# a soft human bend. Targets below are WORLD (armature-space) positions.
_IK_REST_HEAD = Vector((-0.523, -0.25, 0.89))
_IK_REST_ROT = pb["IK_hand.R"].bone.matrix_local.to_3x3()

def place_goal(frame, wx, wy, wz):
    target = Vector((wx, wy, wz))
    loc = _IK_REST_ROT.transposed() @ (target - _IK_REST_HEAD)
    set_loc("IK_hand.R", frame, loc.x, loc.y, loc.z)

POINT_WORLD = [(1, (-0.523, -0.25, 0.89)), (48, (-0.523, -0.25, 0.89)),
               (60, (-0.42, -0.45, 1.05)), (72, (-0.30, -0.60, 1.18)),
               (84, (-0.18, -0.66, 1.26)), (96, (-0.12, -0.68, 1.30)),
               (104, (-0.12, -0.70, 1.30)), (112, (-0.12, -0.68, 1.30)),
               (168, (-0.12, -0.68, 1.30))]
for f, (wx, wy, wz) in POINT_WORLD:
    place_goal(f, wx, wy, wz)
print("KEYED IK_hand.R point arc (world targets, lands f96, within reach)", flush=True)

# ---------------------------------------------------------------- FINGERS (wrist leads, fingers lag 2-4f; taper seg1 0.5x seg2 0.8x seg3 1.0x)
# CURL AXIS (diag_finger.log): Z is the true curl axis (tip-wrist dist
# -0.0356 at -0.6 rad), X is weak (-0.0158), Y is twist (-0.0002).
# Curl = Z primary + X secondary. finger2 = index (straight),
# finger1 = thumb (slight), fingers 3/4/5 curl to -0.6 Z / -0.2 X.
# NOTE (diag_ctrl.log): CTRL_brow / CTRL_eye_look are UNCONNECTED controls
# (Limit Location only, no children, no drivers) — the brow/gaze keys above
# have no visible effect on this base; disclosed in the gate report. The
# expression rung is carried by head tilt/turn + breath. The face-kit
# presets in the rig's dg_build JSON are an unverified lead for the
# face-fix lane, not chased here.
CURL_Z = [(1, 0.0), (48, 0.0), (62, -0.15), (74, -0.35), (86, -0.50),
          (98, -0.60), (168, -0.60)]
CURL_X = [(1, 0.0), (48, 0.0), (62, -0.05), (74, -0.12), (86, -0.17),
          (98, -0.20), (168, -0.20)]
THUMB_Z = [(1, 0.0), (48, 0.0), (62, -0.05), (98, -0.15), (168, -0.15)]
THUMB_X = [(1, 0.0), (48, 0.0), (62, -0.02), (98, -0.05), (168, -0.05)]
for fi, table_z, table_x in ((3, CURL_Z, CURL_X), (4, CURL_Z, CURL_X),
                             (5, CURL_Z, CURL_X), (1, THUMB_Z, THUMB_X)):
    for seg, mult in ((1, 0.5), (2, 0.8), (3, 1.0)):
        name = f"finger{fi}-{seg}.R"
        if name not in pb:
            print("FINGER MISSING:", name, flush=True)
            continue
        # key Z and X together: set both components per frame, one key call
        for (fz, vz), (fx, vx) in zip(table_z, table_x):
            assert fz == fx
            b = pb[name]
            b.rotation_mode = "XYZ"
            b.rotation_euler = (vx * mult, 0.0, vz * mult)
            b.keyframe_insert(data_path="rotation_euler", frame=fz)
print("KEYED fingers .R (Z-primary curl: index straight, 3/4/5 curl, thumb slight)", flush=True)

# ---------------------------------------------------------------- HAIR (LAST pass)
# chains HAIR_front_13..18 + HAIR_back_19..35, segments _00.._NN.
# Per-segment weight grows toward the tip (roots pinned, tips free);
# lag grows toward the tip (2-8f); values follow the head yaw with lag +
# a slow wind oscillation. Rotation about local X (fore-aft) and Z (side);
# never Y (would twist the strands).
chains = {}
for b in pb:
    m = re.match(r"(HAIR_(?:front|back)_(\d+))_(\d+)$", b.name)
    if m:
        chains.setdefault(m.group(1), []).append((int(m.group(3)), b.name))
for c in chains:
    chains[c].sort()
print(f"HAIR chains found: {len(chains)}", flush=True)
for c, segs in sorted(chains.items()):
    print(f"  {c}: {len(segs)} segments", flush=True)

yaw_keys = [(f, y) for f, (x, y, z) in HEAD]
pitch_keys = [(f, x) for f, (x, y, z) in HEAD]

def wind_z(f):
    return 0.03 * math.sin(f * 0.11) + 0.015 * math.sin(f * 0.23 + 1.7)

def wind_x(f):
    return 0.01 * math.sin(f * 0.09 + 0.5)

HAIR_FRAMES = list(range(1, 169, 12)) + [168]
HAIR_FRAMES = sorted(set(HAIR_FRAMES))
for c, segs in sorted(chains.items()):
    n = len(segs)
    denom = n * (n + 1) / 2.0
    for i, (idx, name) in enumerate(segs):
        wgt = 1.2 * (i + 1) / denom        # grows root -> tip
        lag = min(i + 2, 8)                 # 2-8f lag, tips lag most
        for f in HAIR_FRAMES:
            fl = f - lag
            # head-follow: hair swings opposite the turn, delayed
            yaw_now = lerp_keys(yaw_keys, f)
            yaw_then = lerp_keys(yaw_keys, fl)
            follow_z = -0.55 * (yaw_now - yaw_then) * 3.0
            follow_z = max(-0.08, min(0.08, follow_z))
            pitch_then = lerp_keys(pitch_keys, fl)
            follow_x = -0.4 * pitch_then
            # decay after the point lands: hair settles through the held beat
            decay = 1.0 if f <= 96 else max(0.35, 1.0 - (f - 96) / 160.0)
            rz = (follow_z + wind_z(f)) * wgt * decay
            rx = (follow_x + wind_x(f)) * wgt * decay * 0.6
            set_rot(name, f, rx, 0.0, rz)
print(f"KEYED hair ({len(chains)} chains, frames {HAIR_FRAMES[0]}..{HAIR_FRAMES[-1]} step 12)", flush=True)

# ---------------------------------------------------------------- GRAPH EDITOR pass: BEZIER + AUTO_CLAMPED everywhere
act = rig.animation_data.action
slot = rig.animation_data.action_slot
n_fc = 0
for layer in act.layers:
    for strip in layer.strips:
        for fc in strip.channelbag(slot).fcurves:
            n_fc += 1
            for kp in fc.keyframe_points:
                kp.interpolation = 'BEZIER'
                kp.handle_left_type = 'AUTO_CLAMPED'
                kp.handle_right_type = 'AUTO_CLAMPED'
            fc.update()
print(f"GRAPH-EDITOR pass: {n_fc} fcurves -> BEZIER + AUTO_CLAMPED", flush=True)

# ---------------------------------------------------------------- F-CURVE NOISE on hair TIP segments only (secondary channels)
# Verified settings (probe_axes.log): scale 6.0, strength 0.012, phase 3.0,
# depth 1, blend ADD, range 1-168.
noise_count = 0
for ci, (c, segs) in enumerate(sorted(chains.items())):
    for idx, name in segs[-3:]:  # last 3 segments = tips
        for layer in act.layers:
            for strip in layer.strips:
                for fc in strip.channelbag(slot).fcurves:
                    if fc.data_path == f'pose.bones["{name}"].rotation_euler' and fc.array_index in (0, 2):
                        mod = fc.modifiers.new("NOISE")
                        mod.scale = 6.0
                        mod.strength = 0.012
                        mod.phase = 3.0 + ci * 0.7
                        mod.depth = 1
                        mod.blend_type = "ADD"
                        mod.use_restricted_range = True
                        mod.frame_start = 1
                        mod.frame_end = 168
                        noise_count += 1
print(f"NOISE: {noise_count} F-Curve Noise modifiers on hair tips "
      f"(scale=6.0 strength=0.012 phase=3.0+0.7/chain depth=1 blend=ADD range=1-168)", flush=True)

# ---------------------------------------------------------------- SAVE the COPY
bpy.ops.wm.save_mainfile(filepath=f"{W}/tammy_proof_clip.blend")
print("SAVED", f"{W}/tammy_proof_clip.blend", flush=True)
print("BUILD DONE — test frames next: f1, f48, f96, f168", flush=True)
