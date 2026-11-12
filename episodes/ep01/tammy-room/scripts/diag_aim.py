# Numeric aim diagnostic: where does PathCam actually point at f072 / f096?
# Adds bright marker spheres on the back wall / desk, renders small tests,
# and prints the evaluated rotation + the ray hit on Y=0 for each key.
import bpy
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
scene = bpy.context.scene

hero = bpy.data.objects["HeroCam"]
hero.location = (3.0, 5.0, 2.0)
hero.rotation_euler = (Vector((3.0, 0.0, 0.9)) - Vector((3.0, 5.0, 2.0))).to_track_quat("-Z", "Y").to_euler()
hero.data.lens = 32.0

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


def aim(loc, target):
    d = Vector(target) - Vector(loc)
    return d.to_track_quat("-Z", "Y").to_euler()


KEYS = [
    (1,  (3.0, 5.0, 2.0), (3.0, 0.0, 1.0), 32.0),
    (24, (1.4, 4.8, 1.9), (2.0, 0.0, 1.1), 32.0),
    (48, (4.6, 4.8, 1.9), (4.0, 0.0, 1.1), 32.0),
    (72, (2.6, 4.6, 1.9), (2.5, 0.0, 1.5), 70.0),
    (96, (1.8, 3.6, 1.6), (1.25, 1.0, 0.75), 50.0),
]
for f, cloc, tloc, lens in KEYS:
    cam.location = cloc
    cam.rotation_euler = aim(cloc, tloc)
    cam.data.lens = lens
    cam.keyframe_insert(data_path="location", frame=f)
    cam.keyframe_insert(data_path="rotation_euler", frame=f)
    cam.data.keyframe_insert(data_path="lens", frame=f)
scene.frame_start = 1
scene.frame_end = 96

# marker spheres: bright emission, on the back wall at X=2.5, Z = 1.0/1.5/2.0/2.5
# + one at the desk target (1.25, 1.0, 0.75)
def marker(name, loc, color):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.07, location=loc)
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

marker("Mark_Z10", (2.5, 0.05, 1.0), (1.0, 0.0, 0.0))   # RED = Z 1.0
marker("Mark_Z15", (2.5, 0.05, 1.5), (0.0, 1.0, 0.0))   # GREEN = Z 1.5 (wigs target)
marker("Mark_Z20", (2.5, 0.05, 2.0), (0.0, 0.0, 1.0))   # BLUE = Z 2.0
marker("Mark_Z25", (2.5, 0.05, 2.5), (1.0, 1.0, 0.0))   # YELLOW = Z 2.5
marker("Mark_Desk", (1.25, 1.0, 0.75), (1.0, 0.0, 1.0))  # MAGENTA = desk target

scene.render.resolution_x = 480
scene.render.resolution_y = 206
scene.eevee.taa_render_samples = 4
scene.render.image_settings.file_format = "PNG"

for f in (72, 96):
    scene.frame_set(f)
    # evaluated rotation + view direction + ray hit on back wall Y=0
    mw = cam.matrix_world
    origin = Vector(mw.translation)
    fwd = (mw.to_quaternion() @ Vector((0, 0, -1))).normalized()
    print(f"FRAME {f}: loc={tuple(round(v, 3) for v in cam.location)} "
          f"rot_deg={tuple(round(v * 57.2958, 2) for v in cam.rotation_euler)} "
          f"lens={cam.data.lens} fwd={tuple(round(v, 3) for v in fwd)}")
    if abs(fwd.y) > 1e-6:
        t = (0.0 - origin.y) / fwd.y
        hit = origin + fwd * t
        print(f"FRAME {f}: frame-center ray hits Y=0 at {tuple(round(v, 3) for v in hit)}")
    scene.render.filepath = WORKDIR + f"/renders/diag_aim_f{f:03d}.png"
    bpy.ops.render.render(write_still=True)
    print("DIAG STILL DONE f", f)

print("DIAG AIM DONE")
