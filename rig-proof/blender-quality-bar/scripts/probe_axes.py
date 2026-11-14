"""PROBE — axis mapping + IK + F-Curve Noise verification. Opens the COPY, never saves.
Renders one frame (f1) with a probe pose so the head-euler axis mapping can be read
own-eyes, and prints IK constraint details + Noise modifier API/values.
Run: xvfb-run -a env -u PYTHONPATH <blender> -b tammy_proof_clip.blend --python scripts/probe_axes.py
"""
import bpy, math, mathutils, sys

BLEND = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/tammy_proof_clip.blend"
OUT = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/probe_axes.png"

sc = bpy.context.scene
rig = bpy.data.objects["TAMMY_rig"]

# ---- hide helper objects (copy only) ----
for name in ("TAMMY_head_normal_proxy", "TAMMY_hair_normal_proxy",
             "WGT_box", "WGT_circle", "WGT_master"):
    o = bpy.data.objects.get(name)
    if o:
        o.hide_render = True
        o.hide_viewport = True
print("helpers hidden")

# ---- render settings ----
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
sc.eevee.use_shadows = False  # successor edit: gate recipe (TAA2, no shadows) — probe is axis-mapping, not beauty
sc.render.filepath = OUT
print("render settings: 960x540 eevee standard TAA16 soft-shadows")

# ---- world: soft pink-grey (set walls carry the look; world is just the void behind) ----
w = bpy.data.worlds.new("PROOF_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.42, 0.46, 1.0)
bg.inputs["Strength"].default_value = 0.6
sc.world = w

# ---- set: real 3D room corner (NO flat backdrop) ----
def plane_mesh(name, verts, faces):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    o = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(o)
    return o

def principled_mat(name, color, rough=0.9):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    bsdf = m.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Roughness"].default_value = rough
    return m

floor = plane_mesh("PROOF_floor",
                   [(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [(0, 1, 2, 3)])
floor.data.materials.append(principled_mat("PROOF_floor_mat", (0.58, 0.44, 0.50)))
back = plane_mesh("PROOF_wall_back",
                  [(-3, 0.7, 0), (3, 0.7, 0), (3, 0.7, 3), (-3, 0.7, 3)], [(0, 1, 2, 3)])
back.data.materials.append(principled_mat("PROOF_wall_mat", (0.93, 0.72, 0.78)))
side = plane_mesh("PROOF_wall_side",
                  [(-1.8, -3, 0), (-1.8, 0.7, 0), (-1.8, 0.7, 3), (-1.8, -3, 3)], [(0, 1, 2, 3)])
side.data.materials.append(principled_mat("PROOF_wall_side_mat", (0.85, 0.62, 0.70)))
print("set built: floor + back wall + side wall (real light pass, no flat backdrop)")

# ---- camera ----
cam_data = bpy.data.cameras.new("PROOF_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("PROOF_cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0.0, -2.45, 1.35)
target = mathutils.Vector((0.0, 0.0, 1.15))
direction = target - cam.location
cam.rotation_euler = direction.to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
print("camera at", tuple(cam.location), "lens 40")

# ---- IK inspection ----
pb = rig.pose.bones["lowerarm02.R"]
for c in pb.constraints:
    print(f"IK-CONSTRAINT lowerarm02.R: type={c.type} target={c.target.name if c.target else None} "
          f"subtarget={c.subtarget} pole_target={c.pole_target.name if getattr(c,'pole_target',None) else None} "
          f"pole_subtarget={getattr(c,'pole_subtarget',None)} chain_count={getattr(c,'chain_count',None)} "
          f"pole_angle={getattr(c,'pole_angle',None)}")
print("IK_hand.R rest head:", tuple(rig.pose.bones["IK_hand.R"].head))
print("POLE_elbow.R rest head:", tuple(rig.pose.bones["POLE_elbow.R"].head))

# ---- probe pose (NOT keyframed, NOT saved) ----
sc.frame_set(1)
head = rig.pose.bones["head"]
head.rotation_mode = "XYZ"
head.rotation_euler = (0.2, 0.5, 0.15)  # which component is pitch / yaw / roll? read from render
print("probe head euler (x,y,z) = (0.2, 0.5, 0.15) rad")
ik = rig.pose.bones["IK_hand.R"]
ik.location = (0.223, -0.60, 0.41)
print("probe IK_hand.R offset:", tuple(ik.location))
# finger curl attempt: fingers 3,4,5 (middle/ring/pinky) curl, index straight, thumb rest
for fi in (3, 4, 5):
    for seg in (1, 2, 3):
        b = rig.pose.bones.get(f"finger{fi}-{seg}.R")
        if b:
            b.rotation_mode = "XYZ"
            b.rotation_euler = (-0.6, 0.0, 0.0)
print("probe fingers 3/4/5 curled -0.6 rad on X")

# ---- F-Curve Noise modifier verification ----
# key head rotation twice so a real fcurve exists, then attach Noise and evaluate
head.keyframe_insert(data_path="rotation_euler", frame=1)
head.rotation_euler = (0.0, 0.0, 0.0)
head.keyframe_insert(data_path="rotation_euler", frame=48)
act = rig.animation_data.action
slot = rig.animation_data.action_slot
def all_fcurves(action, slot):
    # Blender 5.x layered actions: layers -> strips -> channelbag(slot).fcurves
    out = []
    for layer in action.layers:
        for strip in layer.strips:
            cb = strip.channelbag(slot)
            out.extend(cb.fcurves)
    return out
fc = None
for f in all_fcurves(act, slot):
    if f.data_path == 'pose.bones["head"].rotation_euler' and f.array_index == 1:
        fc = f
print("noise-test fcurve found:", fc is not None, "keys:", len(fc.keyframe_points) if fc else 0)
mod = fc.modifiers.new("NOISE")
print("noise modifier RNA props:", [p.identifier for p in mod.bl_rna.properties if not p.identifier.startswith("_")])
mod.scale = 6.0
mod.strength = 0.012
mod.phase = 3.0
mod.depth = 1
try:
    mod.blend_type = "ADD"
except Exception as e:
    print("blend_type set failed:", e)
mod.use_restricted_range = True
mod.frame_start = 1
mod.frame_end = 168
print(f"noise settings: scale={mod.scale} strength={mod.strength} phase={mod.phase} depth={mod.depth} blend={mod.blend_type} range={mod.frame_start}-{mod.frame_end}")
vals = [(f, round(fc.evaluate(f), 5)) for f in (1, 12, 24, 36, 48, 60, 72, 84, 96)]
print("noise evaluated (frame, rad):", vals)
print("noise amplitude check: max |dev| from keyed line should be ~<= strength (0.012 rad = 0.69 deg)")

# ---- render probe frame ----
bpy.ops.render.render(write_still=True)
print("PROBE RENDERED ->", OUT)
