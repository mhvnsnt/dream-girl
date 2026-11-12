# Camera-path test v2 for Tammy's camera-mapped room.
# FIXES vs v1 (predecessor):
#  (1) SEPARATE render camera (PathCam). HeroCam stays FIXED at the hero
#      position as the UV projector — the projection can never slide.
#      (v1 animated HeroCam itself; the UVs happened to stay static, but a
#      fixed projector guarantees it by construction.)
#  (2) SAFE-ZONE path: the camera never gets closer than Y=3.6 to the back
#      wall. v1's orbit (Y=1.8) and truck-in (Y=2.8, steep down) SMEARED —
#      the floor/desk at glancing angles stretch the hero projection into
#      streaks (f072 bottom half, f096 whole frame). Close-ups are done by
#      LENS ZOOM from the hero distance, not by moving in: zoom changes FOV,
#      it does not break the projection.
#  (3) World background = soft pink wash (plate pink) so any ray that clears
#      the back wall reads as pink, not black bars (v1 f072 top corners).
# Path: hero -> pan left -> pan right -> ZOOM into wigs (lens 70) ->
#       modest truck-in + zoom to desk (lens 50).
# Renders key stills at 960x412 + a 96f test clip at 640x275.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene

# --- world background: soft pink wash (matches the plate) ---
world = bpy.data.worlds.new("PinkWash") if not bpy.data.worlds else bpy.data.worlds[0]
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.85, 0.62, 0.62, 1.0)
bg.inputs["Strength"].default_value = 1.0
scene.world = world

# --- projector stays fixed at the hero position ---
hero = bpy.data.objects["HeroCam"]
hero.location = (3.0, 5.0, 2.0)
hero.rotation_euler = (Vector((3.0, 0.0, 0.9)) - Vector((3.0, 5.0, 2.0))).to_track_quat("-Z", "Y").to_euler()
hero.data.lens = 32.0

# --- render camera (separate object) ---
if "PathCam" in bpy.data.objects:
    cam = bpy.data.objects["PathCam"]
else:
    bpy.ops.object.camera_add(location=(3.0, 5.0, 2.0))
    cam = bpy.context.active_object
    cam.name = "PathCam"
    cam.data.clip_start = 0.05
    cam.data.clip_end = 100.0
scene.camera = cam

bpy.ops.object.empty_add(location=(3.0, 0.0, 1.0))
tgt = bpy.context.active_object
tgt.name = "CamTarget"
if not any(c.type == "TRACK_TO" for c in cam.constraints):
    con = cam.constraints.new("TRACK_TO")
    con.target = tgt
    con.track_axis = "TRACK_NEGATIVE_Z"
    con.up_axis = "UP_Y"

# path keys: (frame, cam loc, target loc, lens)
KEYS = [
    (1,  (3.0, 5.0, 2.0), (3.0, 0.0, 1.0), 32.0),   # hero
    (24, (1.4, 4.8, 1.9), (2.0, 0.0, 1.1), 32.0),   # pan left
    (48, (4.6, 4.8, 1.9), (4.0, 0.0, 1.1), 32.0),   # pan right
    (72, (2.6, 4.6, 1.9), (2.5, 0.0, 1.5), 70.0),   # ZOOM into wigs (no move-in)
    (96, (1.8, 3.6, 1.6), (1.25, 1.0, 0.75), 50.0),  # modest truck-in + zoom to desk
]
for f, cloc, tloc, lens in KEYS:
    cam.location = cloc
    cam.keyframe_insert(data_path="location", frame=f)
    cam.data.lens = lens
    cam.data.keyframe_insert(data_path="lens", frame=f)
    tgt.location = tloc
    tgt.keyframe_insert(data_path="location", frame=f)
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
    scene.render.filepath = WORKDIR + f"/renders/path2_f{f:03d}.png"
    bpy.ops.render.render(write_still=True)
    print("STILL DONE f", f)

# test clip at 640x275 (parallax proof, not a show clip)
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
print("PATH V2 DONE")
