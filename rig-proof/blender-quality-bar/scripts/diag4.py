"""DIAG4 — compositor + light transforms; add one test light aimed at the wall.
Prints: sc.use_nodes + compositor nodes/links, every light's location/rotation/
energy/size/shape. Adds TEST area light at (0,-2,2) aimed at (0,0.7,1.5),
renders 480x270. If the wall brightens, v4 lights just don't cover the set.
If the background is still white, the compositor is the suspect.
"""
import bpy, mathutils
from mathutils import Vector

sc = bpy.context.scene
print("USE_NODES (compositor):", sc.use_nodes)
cng = getattr(sc, "compositing_node_group", None)
print("COMP NODE GROUP:", cng.name if cng else None)
if cng:
    print("COMP NODES:", [(n.type, n.name) for n in cng.nodes])
    print("COMP LINKS:", [(l.from_node.name, l.from_socket.name, l.to_node.name, l.to_socket.name) for l in cng.links])
for o in bpy.data.objects:
    if o.type == 'LIGHT':
        print(f"LIGHT {o.name} type={o.data.type} energy={o.data.energy} "
              f"loc={tuple(round(v,2) for v in o.location)} "
              f"rot={tuple(round(v,2) for v in o.rotation_euler)} "
              f"shape={o.data.shape} size={getattr(o.data, 'size', None)} "
              f"size_y={getattr(o.data, 'size_y', None)}")

# world: soft pink-grey, linked (verified linked in diag3)
w = bpy.data.worlds.new("DIAG4_world")
w.use_nodes = True
bg = w.node_tree.nodes["Background"]
bg.inputs["Color"].default_value = (0.55, 0.42, 0.46, 1.0)
bg.inputs["Strength"].default_value = 0.6
sc.world = w

me = bpy.data.meshes.new("DIAG4_wall")
me.from_pydata([(-3, 0.7, 0), (3, 0.7, 0), (3, 0.7, 3), (-3, 0.7, 3)], [], [(0, 1, 2, 3)])
me.update()
o = bpy.data.objects.new("DIAG4_wall", me)
sc.collection.objects.link(o)
m = bpy.data.materials.new("DIAG4_mat")
m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.93, 0.72, 0.78, 1.0)
o.data.materials.append(m)

# test light: area, in front of the wall, aimed at the wall centre
ld = bpy.data.lights.new("DIAG4_light", type='AREA')
ld.energy = 1000.0
ld.shape = 'DISK'
ld.size = 1.0
lo = bpy.data.objects.new("DIAG4_light", ld)
sc.collection.objects.link(lo)
lo.location = (0.0, -2.0, 2.0)
lo.rotation_euler = (Vector((0.0, 0.7, 1.5)) - lo.location).to_track_quat('-Z', 'Y').to_euler()
print("TEST LIGHT at", tuple(lo.location), "aimed at wall centre")

cam_data = bpy.data.cameras.new("DIAG4_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("DIAG4_cam", cam_data)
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
sc.render.filepath = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/diag4.png"
bpy.ops.render.render(write_still=True)
print("DIAG4 RENDERED")
