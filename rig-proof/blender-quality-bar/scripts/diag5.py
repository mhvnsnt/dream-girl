"""DIAG5 — one render, three test strips at y=0.7 (all at z 0..3, x -3..3):
  LEFT  (x -3..-1): Principled pink, ORIGINAL winding (as probe/diag2-4).
  MID   (x -1..+1): Principled pink, REVERSED winding.
  RIGHT (x +1..+3): EMISSION pink (strength 1) — reference.
Plus the same 1000W test area light aimed at the wall. Sample the three
strips: if MID bright and LEFT dark -> winding was the bug; if only RIGHT
bright -> Eevee lights don't light Principled here -> set must be Emission.
"""
import bpy, mathutils
from mathutils import Vector

sc = bpy.context.scene
w = bpy.data.worlds.new("DIAG5_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.42, 0.46, 1.0)
bg.inputs["Strength"].default_value = 0.6
sc.world = w

def strip(name, x0, x1, flip, mat):
    me = bpy.data.meshes.new(name)
    v = [(x0, 0.7, 0), (x1, 0.7, 0), (x1, 0.7, 3), (x0, 0.7, 3)]
    f = [(0, 3, 2, 1)] if flip else [(0, 1, 2, 3)]
    me.from_pydata(v, [], f)
    me.update()
    o = bpy.data.objects.new(name, me)
    sc.collection.objects.link(o)
    o.data.materials.append(mat)
    return o

pink = (0.93, 0.72, 0.78, 1.0)
mp = bpy.data.materials.new("DIAG5_principled")
mp.use_nodes = True
mp.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = pink
me_mat = bpy.data.materials.new("DIAG5_emission")
me_mat.use_nodes = True
nt = me_mat.node_tree
nt.nodes.clear()
em = nt.nodes.new("ShaderNodeEmission")
em.inputs["Color"].default_value = pink
em.inputs["Strength"].default_value = 1.0
out = nt.nodes.new("ShaderNodeOutputMaterial")
nt.links.new(em.outputs["Emission"], out.inputs["Surface"])

strip("DIAG5_left_orig", -3, -1, False, mp)
strip("DIAG5_mid_flip", -1, 1, True, mp)
strip("DIAG5_right_emis", 1, 3, False, me_mat)

ld = bpy.data.lights.new("DIAG5_light", type='AREA')
ld.energy = 1000.0
ld.shape = 'DISK'
ld.size = 1.0
lo = bpy.data.objects.new("DIAG5_light", ld)
sc.collection.objects.link(lo)
lo.location = (0.0, -2.0, 2.0)
lo.rotation_euler = (Vector((0.0, 0.7, 1.5)) - lo.location).to_track_quat('-Z', 'Y').to_euler()

cam_data = bpy.data.cameras.new("DIAG5_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("DIAG5_cam", cam_data)
sc.collection.objects.link(cam)
cam.location = (0.0, -2.45, 1.35)
cam.rotation_euler = (Vector((0.0, 0.0, 1.15)) - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam
for ob in bpy.data.objects:
    if ob.name.startswith("TAMMY"):
        ob.hide_render = True
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = 480
sc.render.resolution_y = 270
sc.view_settings.view_transform = "Standard"
sc.eevee.taa_render_samples = 2
sc.eevee.use_shadows = False
sc.render.filepath = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/diag5.png"
bpy.ops.render.render(write_still=True)
print("DIAG5 RENDERED")
