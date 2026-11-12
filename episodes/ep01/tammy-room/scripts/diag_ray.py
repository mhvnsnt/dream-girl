# diag_ray.py — cast rays from the path camera at a given frame through
# the frame centre + corners and report what each ray hits (object + point).
# Settles whether a black frame is void (no hit), a wall, or a bad texture.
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
    (96,  (3.3, 2.4, 1.4),  (3.3, 0.0, 0.65), 50.0),
]
bpy.ops.object.camera_add(location=KEYS[0][1])
cam = bpy.context.active_object
cam.name = "PathCam"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
cam.rotation_mode = "QUATERNION"
for f, loc, tgt, lens in KEYS:
    cam.location = loc
    d = Vector(tgt) - Vector(loc)
    cam.rotation_quaternion = d.to_track_quat("-Z", "Y")
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=f)
    cam.keyframe_insert(data_path="rotation_quaternion", frame=f)
    cam.data.keyframe_insert(data_path="lens", frame=f)
bpy.context.scene.camera = cam

frame = int(sys.argv[sys.argv.index("--") + 1])
bpy.context.scene.frame_set(frame)
print(f"FRAME {frame} cam loc", tuple(round(v, 2) for v in cam.location),
      "lens", round(cam.data.lens, 1))
print(f"FRAME {frame} rot(deg)",
      tuple(round(v, 1) for v in (cam.rotation_euler[0] * 57.2958,
                                  cam.rotation_euler[1] * 57.2958,
                                  cam.rotation_euler[2] * 57.2958)))

deps = bpy.context.evaluated_depsgraph_get()
# camera view frame corners (camera space) -> world rays
vf = cam.data.view_frame(scene=bpy.context.scene)
# vf order: bottom-right, top-right, top-left, bottom-left (camera space)
M = cam.matrix_world
samples = {
    "centre": Vector((0, 0, -1)),
    "top-left": None, "top-right": None,
    "bottom-left": None, "bottom-right": None,
    "mid-left": None, "mid-right": None,
}
# build rays from view-frame corners
corners = [M @ v for v in vf]  # world positions of frame corners
# centre ray = camera forward
fwd = Vector((0, 0, -1))
fwd.rotate(cam.rotation_euler)
samples["centre"] = fwd
# corner rays: from camera location toward each corner point
names = ["bottom-right", "top-right", "top-left", "bottom-left"]
for nm, cp in zip(names, corners):
    samples[nm] = (cp - Vector(cam.location)).normalized()
# mid-left / mid-right: interpolate left edge corners
samples["mid-left"] = ((corners[2] + corners[3]) / 2 - Vector(cam.location)).normalized()
samples["mid-right"] = ((corners[0] + corners[1]) / 2 - Vector(cam.location)).normalized()

for nm, d in samples.items():
    if d is None:
        continue
    hit, loc, nrm, idx, ob, mat = bpy.context.scene.ray_cast(
        deps, Vector(cam.location), d, distance=100.0)
    if hit:
        print(f"  {nm}: HIT {ob.name} at "
              f"({loc.x:.2f},{loc.y:.2f},{loc.z:.2f})")
    else:
        print(f"  {nm}: VOID (no hit)")
print("RAY DONE")
