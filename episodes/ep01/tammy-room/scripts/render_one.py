# render_one.py — render ONE path still per Blender process.
# Why: the VM is shared and OOM-prone; two other lanes are running Blender
# right now (Quezada puppet 1.5GB + another 0.7GB). A multi-render process
# accumulates memory and gets OOM-killed. One render per process keeps the
# peak low and makes a kill cheap to retry. Usage:
#   blender -b --python render_one.py -- <frame> <outfile> [res_x] [res_y]
# e.g. blender -b --python render_one.py -- 72 renders/path4_f072.png 640 275
import bpy
import sys
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

KEYS = [
    (1,   (3.0, 5.0, 2.0),  (3.0, 0.0, 1.0),  32.0),
    (24,  (1.4, 4.8, 1.9),  (2.0, 0.0, 1.1),  32.0),
    (48,  (4.6, 4.8, 1.9),  (4.0, 0.0, 1.1),  32.0),
    (72,  (3.75, 3.0, 1.3), (3.75, 0.0, 1.0), 70.0),
    # f096: the TABLET's real painted position on the BackWall (3.3,0,0.65),
    # from the plate (tablet px ~900-1150, py ~620-700 -> BackWall X 3.1-3.5,
    # Z 0.5-0.8). The DeskTop/DeskFront planes show the WRONG plate regions
    # (plush/plant) and their UVs fall partly outside the plate, so no
    # desk-geometry aim reads clean. The tablet is a flat painting on the
    # wall — this trucks into THAT, which is the honest tablet shot in the
    # room projection. The real tablet detail is the desk close-up
    # (build_desk.py, top-down projector).
    (96,  (3.3, 2.4, 1.4), (3.3, 0.0, 0.65), 50.0),
]

bpy.ops.object.camera_add(location=KEYS[0][1])
cam = bpy.context.active_object
cam.name = "PathCam"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
# QUATERNION rotation — Euler keyframes wrap (f024 Z=-172.9deg to f048
# Z=+172.9deg interpolates through 0deg, spinning the camera into the void;
# see camera_path_v4.py). Quaternions slerp the shortest path.
cam.rotation_mode = "QUATERNION"
# QUATERNION SIGN CONTINUITY (see camera_path_v4.py): negate a key's
# quaternion when its dot with the previous key is negative, else the
# component-lerp passes through zero at the segment midpoint and the
# camera falls back to identity (black frame at f0036/f0060).
prev_q = None
for f, loc, tgt, lens in KEYS:
    cam.location = loc
    d = Vector(tgt) - Vector(loc)
    q = d.to_track_quat("-Z", "Y")
    if prev_q is not None and q.dot(prev_q) < 0:
        q = -q
    cam.rotation_quaternion = q
    prev_q = q
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=f)
    cam.keyframe_insert(data_path="rotation_quaternion", frame=f)
    cam.data.keyframe_insert(data_path="lens", frame=f)

args = sys.argv[sys.argv.index("--") + 1:]
frame = int(args[0])
outfile = args[1]
rx = int(args[2]) if len(args) > 2 else 960
ry = int(args[3]) if len(args) > 3 else 412

scene = bpy.context.scene
scene.camera = cam
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 4  # Emission is flat; samples don't change it
scene.view_settings.view_transform = "Standard"
scene.render.resolution_x = rx
scene.render.resolution_y = ry
scene.frame_set(frame)
scene.render.filepath = outfile
bpy.ops.render.render(write_still=True)
print(f"ONE DONE f{frame} -> {outfile}")
