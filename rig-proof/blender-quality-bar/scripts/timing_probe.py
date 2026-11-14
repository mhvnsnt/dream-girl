"""TIMING + SET VALIDATION probe. Loads the COPY, builds the FIXED set
(Emission materials, flipped winding, linked to sc.collection, frame-filling
room corner), camera pulled back for full body, hides helpers, renders
frames 1-3 at 960x540 TAA2 no-shadows, prints per-frame elapsed.
Never saves. Validates: (a) no white void pixels in-frame, (b) seconds/frame
for the 168f budget, (c) full-body framing.
"""
import bpy, math, mathutils, time
from mathutils import Vector

W = "/home/hatch/workspace/_blender-quality-bar-proof-20261114"
sc = bpy.context.scene
rig = bpy.data.objects["TAMMY_rig"]
for name in ("TAMMY_head_normal_proxy", "TAMMY_hair_normal_proxy",
             "WGT_box", "WGT_circle", "WGT_master"):
    o = bpy.data.objects.get(name)
    if o:
        o.hide_render = True
        o.hide_viewport = True

# subsurf: keep at most ONE per object at L1 (gate finding: one L1 is smoother,
# two = 16x OOM/slow). In-memory only here.
for o in bpy.data.objects:
    subs = [m for m in o.modifiers if m.type == 'SUBSURF']
    for m in subs[1:]:
        m.render_levels = 0
        m.levels = 0
    if subs:
        subs[0].render_levels = 1
        subs[0].levels = 1
print("SUBSURF capped: max one L1 per object", flush=True)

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

# world (kept for any ambient contribution; background itself doesn't render here)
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
    # flipped winding (0,3,2,1): diag5 proved original winding is invisible
    # from the camera side; flipped faces the camera.
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], [(0, 3, 2, 1)])
    me.update()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.data.materials.append(mat)
    return o

# frame-filling room corner: floor + back wall + left wall, oversized so no
# white void shows at the 40mm full-body framing.
floor = plane("PROOF_floor",
              [(-5, -5, 0), (5, -5, 0), (5, 5, 0), (-5, 5, 0)],
              emission_mat("PROOF_floor_mat", (0.42, 0.30, 0.36), 0.85))
back = plane("PROOF_wall_back",
             [(-5, 1.2, 0), (5, 1.2, 0), (5, 1.2, 5), (-5, 1.2, 5)],
             emission_mat("PROOF_wall_mat", (0.93, 0.72, 0.78), 1.0))
side = plane("PROOF_wall_side",
             [(-2.6, -5, 0), (-2.6, 1.2, 0), (-2.6, 1.2, 5), (-2.6, -5, 5)],
             emission_mat("PROOF_wall_side_mat", (0.85, 0.62, 0.70), 1.0))
print("SET built: floor + back + side (Emission, flipped winding, sc.collection)", flush=True)

cam_data = bpy.data.cameras.new("PROOF_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("PROOF_cam", cam_data)
sc.collection.objects.link(cam)
cam.location = (0.0, -3.1, 1.25)
target = Vector((0.0, 0.0, 0.85))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
print("CAMERA at", tuple(round(v, 2) for v in cam.location), "target (0,0,0.85) lens 40", flush=True)

for f in (1, 2, 3):
    t0 = time.time()
    sc.frame_set(f)
    sc.render.filepath = f"{W}/probe/timing_f{f}.png"
    bpy.ops.render.render(write_still=True)
    print(f"TIMING frame {f}: {time.time() - t0:.1f}s", flush=True)
print("TIMING PROBE DONE", flush=True)
