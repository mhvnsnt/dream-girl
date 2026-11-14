"""DIAG — why is the probe background pure white? Inspect-only + one tiny render.
Prints: scene.world + Background node values, film_transparent flag, all
objects + hide_render, then builds the SAME set+camera as probe_axes.py,
hides every TAMMY_* object, renders 480x270 to probe/diag_set.png.
If the set renders pink here, the set code is fine and the probe's white was
film-transparency/alpha; if white again, the world/set setup itself is broken.
"""
import bpy, mathutils

sc = bpy.context.scene
print("WORLD:", sc.world.name if sc.world else None)
if sc.world and sc.world.use_nodes:
    for n in sc.world.node_tree.nodes:
        print("WORLD-NODE:", n.type, n.name,
              [(i.name, tuple(round(v, 3) for v in i.default_value) if hasattr(i.default_value, '__len__') else i.default_value)
               for i in n.inputs if hasattr(i, 'default_value')][:4])
print("FILM_TRANSPARENT:", sc.render.film_transparent)
print("ENGINE:", sc.render.engine, "VIEW_TRANSFORM:", sc.view_settings.view_transform)
print("OBJECTS:", [(o.name, o.type, o.hide_render) for o in bpy.data.objects][:40])

# rebuild probe set + camera exactly as probe_axes.py
w = bpy.data.worlds.new("DIAG_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.42, 0.46, 1.0)
bg.inputs["Strength"].default_value = 0.6
sc.world = w
print("DIAG-WORLD set:", sc.world.name)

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

floor = plane_mesh("DIAG_floor", [(-3, -3, 0), (3, -3, 0), (3, 3, 0), (-3, 3, 0)], [(0, 1, 2, 3)])
floor.data.materials.append(principled_mat("DIAG_floor_mat", (0.58, 0.44, 0.50)))
back = plane_mesh("DIAG_wall_back", [(-3, 0.7, 0), (3, 0.7, 0), (3, 0.7, 3), (-3, 0.7, 3)], [(0, 1, 2, 3)])
back.data.materials.append(principled_mat("DIAG_wall_mat", (0.93, 0.72, 0.78)))
side = plane_mesh("DIAG_wall_side", [(-1.8, -3, 0), (-1.8, 0.7, 0), (-1.8, 0.7, 3), (-1.8, -3, 3)], [(0, 1, 2, 3)])
side.data.materials.append(principled_mat("DIAG_wall_side_mat", (0.85, 0.62, 0.70)))
print("DIAG-SET built; scene objects now:", len(bpy.data.objects))

cam_data = bpy.data.cameras.new("DIAG_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("DIAG_cam", cam_data)
bpy.context.collection.objects.link(cam)
cam.location = (0.0, -2.45, 1.35)
target = mathutils.Vector((0.0, 0.0, 1.15))
cam.rotation_euler = (target - cam.location).to_track_quat("-Z", "Y").to_euler()
sc.camera = cam

for o in bpy.data.objects:
    if o.name.startswith("TAMMY"):
        o.hide_render = True
print("TAMMY objects hidden for diag render")

sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x = 480
sc.render.resolution_y = 270
sc.view_settings.view_transform = "Standard"
sc.eevee.taa_render_samples = 2
sc.eevee.use_shadows = False
sc.render.filepath = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/diag_set.png"
bpy.ops.render.render(write_still=True)
print("DIAG RENDERED")
