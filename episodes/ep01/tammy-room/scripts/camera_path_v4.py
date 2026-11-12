# camera_path_v4.py — CORRECTED path keys + chunked sequence rendering.
# ROOT CAUSE of the f072/f096 misses (map_plate.py, 21:45 CT Nov 12):
# the plate's content does NOT sit where the geometry boxes are. The UV
# Project maps plate pixels by the hero camera's rays, and the plate is
# MIRRORED left-right vs room X (plate-left = room-right, high X).
# Measured ground truth (plate px -> 3D):
#   wigs (blue/black/pink group centre, plate ~800,475) -> (3.75, 0, 1.0)
#     NOT (2.5, 0, 1.5) as v3 assumed. The wigs sit LOW (Z 1.0) and
#     RIGHT-of-centre (X 3.75) on the BackWall.
#   tablet (plate ~1925,700) -> (1.5, 1.0, 0.8) on the DeskTop.
# v3's f072 aimed at (2.5,0,1.5) with 70mm: its frame spanned X 1.3-3.7,
# Z 1.0-2.0 at the wall — the wigs (X 3.2-4.3, Z 1.0) sat at/beyond the
# right+bottom edge, so the frame showed empty upper wall. The v3 stills
# were CORRECT renders of a WRONG aim (the aim math and the lens were
# fine — the red-marker test proved both). v4 aims at the measured points.
# v4 keys:
#   f001 hero      (3.0,5.0,2.0) -> (3.0,0,1.0)   32mm (unchanged)
#   f024 pan left  (1.4,4.8,1.9) -> (2.0,0,1.1)   32mm (unchanged, works)
#   f048 pan right (4.6,4.8,1.9) -> (4.0,0,1.1)   32mm (unchanged, works)
#   f072 zoom wigs (3.75,3.0,1.3) -> (3.75,0,1.0) 70mm (CORRECTED target)
#   f096 truck tablet (3.3,2.4,1.4) -> (3.3,0,0.65) 50mm (tablet's real
#     painted spot on the BackWall; the DeskTop/DeskFront planes show the
#     wrong plate regions, so no desk-geometry aim reads clean)
# CHUNKING (OOM, 21:35 CT): the v3 run died at seq f028 after 5 stills +
# 28 frames in ONE Blender process (memory grows per render). v4 renders
# in separate processes: stills alone, then seq in chunks of <=24 frames.
# Usage: blender -b --python camera_path_v4.py -- stills
#        blender -b --python camera_path_v4.py -- seq 29 48
import bpy
import sys
import math
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

KEYS = [
    (1,   (3.0, 5.0, 2.0),  (3.0, 0.0, 1.0),  32.0),
    (24,  (1.4, 4.8, 1.9),  (2.0, 0.0, 1.1),  32.0),
    (48,  (4.6, 4.8, 1.9),  (4.0, 0.0, 1.1),  32.0),
    (72,  (3.75, 3.0, 1.3), (3.75, 0.0, 1.0), 70.0),
    # f096: tablet's real painted position on the BackWall (3.3,0,0.65).
    # (DeskTop/DeskFront planes show the wrong plate regions; see render_one.)
    (96,  (3.3, 2.4, 1.4), (3.3, 0.0, 0.65), 50.0),
]

bpy.ops.object.camera_add(location=KEYS[0][1])
cam = bpy.context.active_object
cam.name = "PathCam"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
# QUATERNION rotation (not Euler): the v3/v4 Euler keyframes had a WRAP BUG.
# f024 Z=-172.9deg and f048 Z=+172.9deg are 14deg apart via +/-180deg, but
# Euler F-curves interpolate the raw values through 0deg — the camera spun
# ~346deg the wrong way mid-pan (f036 Z=-2.7deg, f040 Z=80deg), pointing
# sideways into the void (black frames f0034+). Quaternions slerp the
# shortest path, so no wrap. This is the fix for the black pan frames.
cam.rotation_mode = "QUATERNION"
# QUATERNION SIGN CONTINUITY: Blender F-curves lerp quaternion components
# raw (not slerp). If consecutive keys are negations (q and -q, same
# rotation), the lerp passes through ZERO at the segment midpoint and
# Blender falls back to identity rotation (camera looks straight down =
# black frame). f0036 and f0060 are the exact midpoints of f024->f048 and
# f048->f072 and rendered black for this reason. Negate a key's quaternion
# when its dot with the previous key is negative so every pair interpolates
# the short way.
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

scene = bpy.context.scene
scene.camera = cam
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 8
scene.view_settings.view_transform = "Standard"

args = sys.argv[sys.argv.index("--") + 1:]
mode = args[0]

if mode == "stills":
    scene.render.resolution_x = 960
    scene.render.resolution_y = 412
    for f, _, _, _ in KEYS:
        scene.frame_set(f)
        scene.render.filepath = f"{WORKDIR}/renders/path4_f{f:03d}.png"
        bpy.ops.render.render(write_still=True)
        print(f"STILL DONE f{f:03d}")
elif mode == "seq":
    f0, f1 = int(args[1]), int(args[2])
    scene.render.resolution_x = 640
    scene.render.resolution_y = 275
    scene.frame_start = f0
    scene.frame_end = f1
    scene.render.filepath = WORKDIR + "/proof/frames/f"
    bpy.ops.render.render(animation=True)
    print(f"SEQ DONE {f0}-{f1}")
print("PATH V4 DONE", mode)
