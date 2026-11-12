# Camera-path test for Tammy's camera-mapped room.
# Opens the built blend, animates the camera along the 000D v2 path
# (pan -> orbit into wigs -> truck-in to desk/tablet), renders key stills
# at each path point + a 96f test clip. Parallax must read: near things
# (mobiles, shelves, bean bag, desk) shift MORE than the back wall.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

scene = bpy.context.scene
cam = bpy.data.objects["HeroCam"]

# look-at empty + Track To (so the camera aims correctly at every key)
bpy.ops.object.empty_add(location=(3.0, 0.0, 1.0))
tgt = bpy.context.active_object
tgt.name = "CamTarget"
con = cam.constraints.new("TRACK_TO")
con.target = tgt
con.track_axis = "TRACK_NEGATIVE_Z"
con.up_axis = "UP_Y"

# path keys: (frame, cam loc, target loc)
KEYS = [
    (1,  (3.0, 5.0, 2.0), (3.0, 0.0, 1.0)),   # hero
    (24, (1.2, 4.6, 1.9), (2.0, 0.0, 1.1)),   # pan left
    (48, (4.8, 4.6, 1.9), (4.0, 0.0, 1.1)),   # pan right
    (72, (2.5, 1.8, 1.6), (2.5, 0.0, 1.5)),   # orbit into the wigs
    (96, (1.6, 2.8, 1.5), (1.25, 1.0, 0.75)), # truck-in to desk/tablet
]
for f, cloc, tloc in KEYS:
    cam.location = cloc
    cam.keyframe_insert(data_path="location", frame=f)
    tgt.location = tloc
    tgt.keyframe_insert(data_path="location", frame=f)
    # smooth easing between keys (Bezier handles, default)
scene.frame_start = 1
scene.frame_end = 96

# key stills at 960x412
scene.render.resolution_x = 960
scene.render.resolution_y = 412
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.eevee.taa_render_samples = 8
for f, _, _ in KEYS:
    scene.frame_set(f)
    scene.render.filepath = WORKDIR + f"/renders/path_f{f:03d}.png"
    bpy.ops.render.render(write_still=True)
    print("STILL DONE f", f)

# test clip at 640x275 for speed (parallax proof, not a show clip)
scene.render.resolution_x = 640
scene.render.resolution_y = 275
scene.eevee.taa_render_samples = 4
scene.render.image_settings.file_format = "FFMPEG"
scene.render.ffmpeg.format = "MPEG4"
scene.render.ffmpeg.codec = "H264"
scene.render.ffmpeg.constant_rate_factor = "MEDIUM"
scene.render.filepath = WORKDIR + "/proof/room-path-test.mp4"
bpy.ops.render.render(animation=True)
print("CLIP DONE:", scene.render.filepath)

bpy.ops.wm.save_as_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
