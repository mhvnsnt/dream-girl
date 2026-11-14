"""DIAG2 — read back the world + collection linkage; render with a RED world.
If the render is red, world works (probe white = something subtler).
If still white, the world is ignored -> build the backdrop from geometry only.
Also prints lights in the scene and whether set objects are in sc.collection.
"""
import bpy, mathutils

sc = bpy.context.scene
print("SCENES:", [s.name for s in bpy.data.scenes], "CTX SCENE:", sc.name)
print("WORLDS in file:", [w.name for w in bpy.data.worlds])
print("LIGHTS:", [(o.name, o.data.type, o.data.energy) for o in bpy.data.objects if o.type == 'LIGHT'])
print("ALL-OBJECTS in scene collection:", len(sc.collection.all_objects))
print("DIAG_floor in scene collection:", "DIAG_floor" in sc.collection.all_objects)

w = bpy.data.worlds.new("DIAG2_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (1.0, 0.0, 0.0, 1.0)
bg.inputs["Strength"].default_value = 1.0
sc.world = w
# read back
rb = sc.world.node_tree.nodes["Background"]
print("READBACK world:", sc.world.name, "color:", tuple(rb.inputs["Color"].default_value),
      "strength:", rb.inputs["Strength"].default_value)
print("READBACK sc.world is w:", sc.world is w)

# one pink wall plane, linked explicitly to the SCENE collection
me = bpy.data.meshes.new("DIAG2_wall")
me.from_pydata([(-3, 0.7, 0), (3, 0.7, 0), (3, 0.7, 3), (-3, 0.7, 3)], [], [(0, 1, 2, 3)])
me.update()
o = bpy.data.objects.new("DIAG2_wall", me)
sc.collection.objects.link(o)
print("DIAG2_wall in scene collection:", "DIAG2_wall" in sc.collection.all_objects,
      "hide_render:", o.hide_render)
m = bpy.data.materials.new("DIAG2_mat")
m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.93, 0.72, 0.78, 1.0)
o.data.materials.append(m)

cam_data = bpy.data.cameras.new("DIAG2_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("DIAG2_cam", cam_data)
sc.collection.objects.link(cam)
cam.location = (0.0, -2.45, 1.35)
cam.rotation_euler = (mathutils.Vector((0.0, 0.0, 1.15)) - cam.location).to_track_quat("-Z", "Y").to_euler()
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
sc.render.filepath = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/diag2.png"
bpy.ops.render.render(write_still=True)
print("DIAG2 RENDERED")
