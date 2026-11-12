# Diagnostic: is the TRACK_TO constraint the aim problem?
# Render ONE frame with a camera whose rotation is set EXPLICITLY via
# to_track_quat (the same method build_room.py used for HeroCam) — no
# constraint. Same position/target/lens as the hero. If this matches
# hero_v1, the constraint was the problem.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene

bpy.ops.object.camera_add(location=(3.0, 5.0, 2.0))
cam = bpy.context.active_object
cam.name = "TestCam"
cam.data.lens = 32.0
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
d = Vector((3.0, 0.0, 0.9)) - Vector((3.0, 5.0, 2.0))
cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
scene.camera = cam
scene.render.resolution_x = 960
scene.render.resolution_y = 412
scene.eevee.taa_render_samples = 8
scene.render.filepath = WORKDIR + "/renders/diag_testcam.png"
bpy.ops.render.render(write_still=True)
print("DIAG DONE")
# also print the rotation for comparison with HeroCam
hero = bpy.data.objects["HeroCam"]
print("TestCam rot deg:", tuple(round(v * 57.2958, 2) for v in cam.rotation_euler))
print("HeroCam rot deg:", tuple(round(v * 57.2958, 2) for v in hero.rotation_euler))
