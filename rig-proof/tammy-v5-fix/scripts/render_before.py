"""render_before.py — BEFORE stills of tammy_v5_fix.blend (pristine copy, rest pose).
No save. Same set/camera recipe as the proof lane (build_clip.py) so the
AFTER stills match exactly. Renders 5 stills to work/renders/before_*:
  before_front.png, before_34.png, before_face_front.png, before_face_34.png,
  before_hand_R.png
Usage: blender -b --factory-startup tammy_v5_fix.blend --python render_before.py
"""
import bpy, os
from mathutils import Vector

OUT = "/home/hatch/workspace/_tammy-base-fix-v5-20261114/work/renders"
sc = bpy.context.scene

# --- scene setup (proof-lane recipe) ---
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = 960
sc.render.resolution_y = 540
sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "Standard"
sc.view_settings.look = "None"
sc.eevee.taa_render_samples = 2
sc.eevee.use_shadows = False

w = bpy.data.worlds.new("FIX_world")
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
    me.from_pydata(verts, [], [(0, 3, 2, 1)])
    me.update()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.data.materials.append(mat)
    return o

plane("FIX_floor", [(-5, -5, 0), (5, -5, 0), (5, 5, 0), (-5, 5, 0)],
      emission_mat("FIX_floor_mat", (0.42, 0.30, 0.36), 0.85))
plane("FIX_wall_back", [(-5, 1.2, 0), (5, 1.2, 0), (5, 1.2, 5), (-5, 1.2, 5)],
      emission_mat("FIX_wall_mat", (0.93, 0.72, 0.78), 1.0))
plane("FIX_wall_side", [(-2.0, -5, 0), (-2.0, 1.2, 0), (-2.0, 1.2, 5), (-2.0, -5, 5)],
      emission_mat("FIX_wall_side_mat", (0.85, 0.62, 0.70), 1.0))

# hide proxies + widgets, cap subsurf to one L1 (proof-lane recipe)
for name in ("TAMMY_head_normal_proxy", "TAMMY_hair_normal_proxy",
             "WGT_box", "WGT_circle", "WGT_master"):
    o = bpy.data.objects.get(name)
    if o:
        o.hide_render = True
for o in bpy.data.objects:
    subs = [m for m in o.modifiers if m.type == 'SUBSURF']
    for m in subs[1:]:
        m.render_levels = 0
        m.levels = 0
    if subs:
        subs[0].render_levels = 1
        subs[0].levels = 1

def make_cam(name, loc, target, lens):
    cd = bpy.data.cameras.new(name)
    cd.lens = lens
    cam = bpy.data.objects.new(name, cd)
    sc.collection.objects.link(cam)
    cam.location = loc
    cam.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return cam

cams = {
    "before_front": make_cam("FIX_cam_front", (0.0, -3.1, 1.25), (0.0, 0.0, 0.85), 40),
    "before_34": make_cam("FIX_cam_34", (1.9, -2.4, 1.35), (0.0, 0.0, 0.85), 40),
    "before_face_front": make_cam("FIX_cam_face_front", (0.0, -1.05, 1.48), (0.0, -0.10, 1.47), 50),
    "before_face_34": make_cam("FIX_cam_face_34", (0.62, -0.82, 1.52), (0.0, -0.10, 1.47), 50),
    "before_hand_R": make_cam("FIX_cam_hand_R", (-0.95, -1.05, 1.02), (-0.52, -0.26, 0.88), 50),
}

for name, cam in cams.items():
    sc.camera = cam
    sc.render.filepath = os.path.join(OUT, name)
    bpy.ops.render.render(write_still=True)
    p = os.path.join(OUT, name + ".png")
    print(f"STILL {name}: {'OK ' + str(os.path.getsize(p)) + 'B' if os.path.exists(p) and os.path.getsize(p) > 0 else 'FAILED'}", flush=True)

print("BEFORE STILLS DONE", flush=True)
