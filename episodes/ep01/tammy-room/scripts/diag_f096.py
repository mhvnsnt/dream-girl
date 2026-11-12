# diag_f096.py — what does the f096 camera actually see?
# Markers: RED = desk-front aim target (1.25,2.0,0.4); GREEN = tablet's
# real painted position on the BackWall (3.3,0,0.65); BLUE = wigs (3.55,0,1.0).
# Prints the evaluated camera location/rotation/lens at frame 96, then
# renders one still so the markers show where the aim really lands.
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
    (96,  (1.25, 3.6, 0.7), (1.25, 2.0, 0.4), 40.0),
]

bpy.ops.object.camera_add(location=KEYS[0][1])
cam = bpy.context.active_object
cam.name = "PathCam"
cam.data.clip_start = 0.05
cam.data.clip_end = 100.0
for f, loc, tgt, lens in KEYS:
    cam.location = loc
    d = Vector(tgt) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=f)
    cam.keyframe_insert(data_path="rotation_euler", frame=f)
    cam.data.keyframe_insert(data_path="lens", frame=f)

bpy.context.scene.camera = cam
bpy.context.scene.frame_set(96)
print("EVAL f96 loc", tuple(round(v, 2) for v in cam.location))
print("EVAL f96 rot(deg)",
      tuple(round(v, 1) for v in (cam.rotation_euler[0] * 57.2958,
                                  cam.rotation_euler[1] * 57.2958,
                                  cam.rotation_euler[2] * 57.2958)))
print("EVAL f96 lens", cam.data.lens)
# forward ray -> where the view centre hits the back wall (Y=0)
import math
loc = Vector(cam.location)
fwd = Vector((0, 0, -1))
fwd.rotate(cam.rotation_euler)
print("EVAL f96 fwd", tuple(round(v, 3) for v in fwd))
if abs(fwd.y) > 1e-6:
    t = -loc.y / fwd.y
    hit = loc + fwd * t
    print("EVAL f96 centre hits Y=0 at", tuple(round(v, 2) for v in hit))


def marker(name, loc, color):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.22, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    e = m.node_tree.nodes["Principled BSDF"]
    e.inputs["Base Color"].default_value = (*color, 1.0)
    e.inputs["Emission Color"].default_value = (*color, 1.0)
    e.inputs["Emission Strength"].default_value = 3.0
    ob.data.materials.append(m)


marker("M_RED_DESK", (1.25, 2.0, 0.4), (1, 0, 0))
marker("M_GREEN_TABLET", (3.3, 0.0, 0.65), (0, 1, 0))
marker("M_BLUE_WIGS", (3.55, 0.0, 1.0), (0, 0, 1))

scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.eevee.taa_render_samples = 4
scene.view_settings.view_transform = "Standard"
scene.render.resolution_x = 640
scene.render.resolution_y = 275
scene.render.filepath = WORKDIR + "/renders/diag_f096_markers.png"
bpy.ops.render.render(write_still=True)
print("DIAG F096 DONE")
