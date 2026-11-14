"""DIAG3 — test the world-link hypothesis: print node links of a fresh world,
explicitly link Background->Output, render. Expect RED background if fixed.
Also re-render the pink wall with the fixed world for a brightness read.
"""
import bpy, mathutils

sc = bpy.context.scene
w = bpy.data.worlds.new("DIAG3_world")
w.use_nodes = True
nt = w.node_tree
print("NODES:", [(n.type, n.name) for n in nt.nodes])
print("LINKS:", [(l.from_node.name, l.from_socket.name, l.to_node.name, l.to_socket.name) for l in nt.links])
bg = nt.nodes["Background"]
out = nt.nodes.get("World Output")
print("OUTPUT NODE:", out.name if out else None)
if out:
    if not any(l.to_node == out for l in nt.links):
        nt.links.new(bg.outputs["Color"], out.inputs["Surface"])
        print("LINK ADDED Background.Color -> Output.Surface")
bg.inputs["Color"].default_value = (1.0, 0.0, 0.0, 1.0)
bg.inputs["Strength"].default_value = 1.0
sc.world = w
print("LINKS NOW:", [(l.from_node.name, l.to_node.name) for l in nt.links])

me = bpy.data.meshes.new("DIAG3_wall")
me.from_pydata([(-3, 0.7, 0), (3, 0.7, 0), (3, 0.7, 3), (-3, 0.7, 3)], [], [(0, 1, 2, 3)])
me.update()
o = bpy.data.objects.new("DIAG3_wall", me)
sc.collection.objects.link(o)
m = bpy.data.materials.new("DIAG3_mat")
m.use_nodes = True
m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (0.93, 0.72, 0.78, 1.0)
o.data.materials.append(m)

cam_data = bpy.data.cameras.new("DIAG3_cam")
cam_data.lens = 40
cam = bpy.data.objects.new("DIAG3_cam", cam_data)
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
sc.render.filepath = "/home/hatch/workspace/_blender-quality-bar-proof-20261114/probe/diag3.png"
bpy.ops.render.render(write_still=True)
print("DIAG3 RENDERED")
