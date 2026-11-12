# Bracket test: aim PathCam at 4 different back-wall heights and see which one
# actually puts the wigs + green marker in frame. Explicit view_layer.update()
# before each render (suspect: stale depsgraph transform in headless renders).
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene
scene.frame_set(1)

bpy.ops.object.camera_add(location=(3.0, 5.0, 2.0))
cam = bpy.context.active_object
cam.name = "PathCamBracket"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
scene.camera = cam


def aim(loc, target):
    d = Vector(target) - Vector(loc)
    return d.to_track_quat("-Z", "Y").to_euler()


# big green marker in FRONT of the wig box (should be huge at frame center
# when the aim is right)
bpy.ops.mesh.primitive_uv_sphere_add(radius=0.25, location=(2.5, 0.55, 1.5))
ob = bpy.context.active_object
ob.name = "Mark_Z15"
mat = bpy.data.materials.new("MarkMat")
mat.use_nodes = True
nt = mat.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
emi = nt.nodes.new("ShaderNodeEmission")
emi.inputs["Color"].default_value = (0.0, 1.0, 0.0, 1.0)
emi.inputs["Strength"].default_value = 5.0
nt.links.new(emi.outputs["Emission"], out.inputs["Surface"])
ob.data.materials.append(mat)

scene.render.resolution_x = 480
scene.render.resolution_y = 206
scene.eevee.taa_render_samples = 4
scene.render.image_settings.file_format = "PNG"

for tz in (0.5, 1.0, 1.5, 2.0):
    cam.location = (2.6, 4.6, 1.9)
    cam.rotation_euler = aim((2.6, 4.6, 1.9), (2.5, 0.0, tz))
    cam.data.lens = 70.0
    bpy.context.view_layer.update()
    mw = cam.matrix_world
    fwd = (mw.to_quaternion() @ Vector((0, 0, -1))).normalized()
    origin = Vector(mw.translation)
    t = (0.0 - origin.y) / fwd.y
    hit = origin + fwd * t
    print(f"TARGET Z={tz}: rot_deg={tuple(round(v * 57.2958, 2) for v in cam.rotation_euler)} "
          f"ray hits Y=0 at {tuple(round(v, 3) for v in hit)}")
    scene.render.filepath = WORKDIR + f"/renders/diag_bracket_Z{tz:.1f}.png"
    bpy.ops.render.render(write_still=True)
    print(f"BRACKET STILL DONE Z={tz}")

print("DIAG BRACKET DONE")
