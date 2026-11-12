# Camera-path test v3 for Tammy's camera-mapped room.
# FIXES vs v2:
#  (1) NO Track To constraint — v2's constraint gave PathCam a WRONG rotation
#      (proven: explicit to_track_quat reproduces hero_v1 EXACTLY, diff 0.0).
#      Rotation is set EXPLICITLY at every keyframe via to_track_quat,
#      exactly like build_room.py did for HeroCam.
#  (2) Clip rendered as a PNG SEQUENCE + ffmpeg assembly. Blender 5.2's
#      image_settings.file_format enum has NO 'FFMPEG' — v2 crashed on it
#      (and never saved the blend, so PathCam/keys were lost).
#  (3) HeroCam stays FIXED at the hero position as the UV projector.
#  (4) Safe-zone path kept: camera never closer than Y=3.6; close-ups by
#      LENS ZOOM from the hero distance; world = soft pink wash.
# Path: hero -> pan left -> pan right -> ZOOM into wigs (lens 70) ->
#       modest truck-in + zoom to desk (lens 50).
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene

# world background: soft pink wash (matches the plate)
world = bpy.data.worlds.get("PinkWash")
if world is None:
    world = bpy.data.worlds.new("PinkWash")
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.85, 0.62, 0.62, 1.0)
bg.inputs["Strength"].default_value = 1.0
scene.world = world

# projector stays fixed at the hero position
hero = bpy.data.objects["HeroCam"]
hero.location = (3.0, 5.0, 2.0)
hero.rotation_euler = (Vector((3.0, 0.0, 0.9)) - Vector((3.0, 5.0, 2.0))).to_track_quat("-Z", "Y").to_euler()
hero.data.lens = 32.0

# render camera (separate object, explicit rotation, NO constraint)
if "PathCam" in bpy.data.objects:
    cam = bpy.data.objects["PathCam"]
    for c in list(cam.constraints):
        cam.constraints.remove(c)
else:
    bpy.ops.object.camera_add(location=(3.0, 5.0, 2.0))
    cam = bpy.context.active_object
    cam.name = "PathCam"
    cam.data.clip_start = 0.05
    cam.data.clip_end = 100.0
scene.camera = cam


def aim(cam, loc, target):
    d = Vector(target) - Vector(loc)
    return d.to_track_quat("-Z", "Y").to_euler()


# path keys: (frame, cam loc, target loc, lens)
KEYS = [
    (1,  (3.0, 5.0, 2.0), (3.0, 0.0, 1.0), 32.0),    # hero
    (24, (1.4, 4.8, 1.9), (2.0, 0.0, 1.1), 32.0),    # pan left
    (48, (4.6, 4.8, 1.9), (4.0, 0.0, 1.1), 32.0),    # pan right
    (72, (2.6, 4.6, 1.9), (2.5, 0.0, 1.5), 70.0),    # ZOOM into wigs (no move-in)
    (96, (1.8, 3.6, 1.6), (1.25, 1.0, 0.75), 50.0),  # modest truck-in + zoom to desk
]
for f, cloc, tloc, lens in KEYS:
    cam.location = cloc
    cam.rotation_euler = aim(cam, cloc, tloc)
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=f)
    cam.keyframe_insert(data_path="rotation_euler", frame=f)
    cam.data.keyframe_insert(data_path="lens", frame=f)
scene.frame_start = 1
scene.frame_end = 96

# key stills at 960x412
scene.render.resolution_x = 960
scene.render.resolution_y = 412
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.eevee.taa_render_samples = 8
for f, _, _, _ in KEYS:
    scene.frame_set(f)
    scene.render.filepath = WORKDIR + f"/renders/path3_f{f:03d}.png"
    bpy.ops.render.render(write_still=True)
    print("STILL DONE f", f)

# clip as PNG sequence (640x275), assembled with ffmpeg after (see shell)
import os
os.makedirs(WORKDIR + "/proof/frames", exist_ok=True)
scene.render.resolution_x = 640
scene.render.resolution_y = 275
scene.eevee.taa_render_samples = 4
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = WORKDIR + "/proof/frames/f"
bpy.ops.render.render(animation=True)
print("SEQ DONE")

bpy.ops.wm.save_as_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
print("PATH V3 DONE")
