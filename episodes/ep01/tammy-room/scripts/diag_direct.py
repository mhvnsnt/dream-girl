# Direct aim test: NO keyframes, NO frame_set. Set PathCam transform directly
# to the f072 / f096 key values and render. If the wigs/desk appear, the
# keyframe/frame evaluation was the problem. Big markers (r=0.25) this time.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene
scene.frame_set(1)

hero = bpy.data.objects["HeroCam"]
hero.location = (3.0, 5.0, 2.0)
hero.rotation_euler = (Vector((3.0, 0.0, 0.9)) - Vector((3.0, 5.0, 2.0))).to_track_quat("-Z", "Y").to_euler()
hero.data.lens = 32.0

bpy.ops.object.camera_add(location=(3.0, 5.0, 2.0))
cam = bpy.context.active_object
cam.name = "PathCamDirect"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
scene.camera = cam


def aim(loc, target):
    d = Vector(target) - Vector(loc)
    return d.to_track_quat("-Z", "Y").to_euler()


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
    return ob

marker("Mark_Z15", (2.5, 0.55, 1.5), (0.0, 1.0, 0.0))   # GREEN, in FRONT of wig box
marker("Mark_Desk", (1.25, 1.0, 1.0), (1.0, 0.0, 1.0))  # MAGENTA, above desk target

scene.render.resolution_x = 480
scene.render.resolution_y = 206
scene.eevee.taa_render_samples = 4
scene.render.image_settings.file_format = "PNG"

# f072 direct
cam.location = (2.6, 4.6, 1.9)
cam.rotation_euler = aim((2.6, 4.6, 1.9), (2.5, 0.0, 1.5))
cam.data.lens = 70.0
print("DIRECT f072 rot_deg:", tuple(round(v * 57.2958, 2) for v in cam.rotation_euler))
scene.render.filepath = WORKDIR + "/renders/diag_direct_f072.png"
bpy.ops.render.render(write_still=True)
print("DIRECT STILL DONE f072")

# f096 direct
cam.location = (1.8, 3.6, 1.6)
cam.rotation_euler = aim((1.8, 3.6, 1.6), (1.25, 1.0, 0.75))
cam.data.lens = 50.0
print("DIRECT f096 rot_deg:", tuple(round(v * 57.2958, 2) for v in cam.rotation_euler))
scene.render.filepath = WORKDIR + "/renders/diag_direct_f096.png"
bpy.ops.render.render(write_still=True)
print("DIRECT STILL DONE f096")
print("DIAG DIRECT DONE")
