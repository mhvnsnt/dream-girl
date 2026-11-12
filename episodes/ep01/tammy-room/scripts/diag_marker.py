# Marker sanity test: does the marker render at all? Hero view + f072 view.
# Prints scene.camera.name before each render to prove which camera renders.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene
scene.frame_set(1)


def marker(name, loc, color):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    mat = bpy.data.materials.new(name + "Mat")
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Color"].default_value = (*color, 1.0)
    emi.inputs["Strength"].default_value = 5.0
    nt.links.new(emi.outputs["Emission"], out.inputs["Surface"])
    ob.data.materials.append(mat)
    print("MARKER ADDED:", name, "at", loc, "visible:", not ob.hide_render)
    return ob

marker("Mark_Green", (2.5, 0.55, 1.5), (0.0, 1.0, 0.0))
marker("Mark_Red", (3.0, 2.5, 1.5), (1.0, 0.0, 0.0))

# hero view (HeroCam, 32mm)
hero = bpy.data.objects["HeroCam"]
scene.camera = hero
scene.render.resolution_x = 960
scene.render.resolution_y = 412
scene.eevee.taa_render_samples = 4
print("RENDERING HERO, scene.camera =", scene.camera.name)
scene.render.filepath = WORKDIR + "/renders/diag_marker_hero.png"
bpy.ops.render.render(write_still=True)
print("HERO DONE")

# f072 view (fresh camera, direct set, 70mm)
bpy.ops.object.camera_add(location=(2.6, 4.6, 1.9))
cam = bpy.context.active_object
cam.name = "PathCamMark"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
d = Vector((2.5, 0.0, 1.5)) - Vector((2.6, 4.6, 1.9))
cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
cam.data.lens = 70.0
scene.camera = cam
scene.render.resolution_x = 480
scene.render.resolution_y = 206
print("RENDERING F072, scene.camera =", scene.camera.name,
      "rot_deg =", tuple(round(v * 57.2958, 2) for v in cam.rotation_euler),
      "lens =", cam.data.lens)
bpy.context.view_layer.update()
scene.render.filepath = WORKDIR + "/renders/diag_marker_f072.png"
bpy.ops.render.render(write_still=True)
print("F072 DONE")
print("DIAG MARKER DONE")
