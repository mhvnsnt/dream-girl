# Build Tammy's room as a camera-mapped 3D room — v2.
# FIX vs v1 (ROOT CAUSE, measured 15:07 CT Nov 12): v1's plane rotations were
# WRONG. A Blender plane primitive lies in the XY plane (normal +Z, flat).
# v1 gave the WALLS rotation (0,0,0)/(0,0,90°) = still flat/horizontal, and
# the FLOOR/CEILING rotation (+-90,0,0) = vertical. The rotations were
# SWAPPED. Measured proof: BackWall was a horizontal plane at Z=1.5 (Y
# -1.5..1.5, Z constant); DeskTop was a vertical plane at Y=1.3. The hero
# still looked right only because the UV projection paints the plate onto
# whatever geometry is at each screen position from the hero camera — the
# geometry only matters when the camera MOVES, and then the misplaced planes
# caused every path failure (half-frame floor smear = the "Floor" is a
# vertical plane at Y=2.5 sweeping the frame; wigs/desk missing = the
# "BackWall" is a horizontal plane viewed edge-on).
# v2 rotations (a plane in the XY plane, normal +Z):
#   horizontal (floor/ceiling/desk-top): (0,0,0) — normal +Z
#   vertical facing +Y (back wall, desk front): (-90,0,0) — normal +Y
#   vertical facing +X (left wall): (0,90,0) — normal +X; local X -> world Z
#   vertical facing -X (right wall): (0,-90,0) — normal -X; local X -> world Z
#   (side walls: size_x spans world Z, size_y spans world Y — pass (3,5))
# Room coords (m): X = left(0) -> right(6); Y = back wall(0) -> camera/front(5);
# Z = floor(0) -> ceiling(3). Same projection/material/camera as v1.
import bpy
import math
from mathutils import Vector

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
IMG = WORKDIR + "/plates/room-wide-v1.png"

bpy.ops.wm.read_factory_settings(use_empty=True)

img = bpy.data.images.load(IMG, check_existing=True)
IW, IH = img.size
print("plate:", IW, IH, "aspect", IW / IH)

mat = bpy.data.materials.new("RoomPlate")
mat.use_nodes = True
nt = mat.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
emi = nt.nodes.new("ShaderNodeEmission")
emi.inputs["Strength"].default_value = 1.0
uvn = nt.nodes.new("ShaderNodeUVMap")
uvn.uv_map = "UVProject"
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = img
tex.interpolation = "Linear"
nt.links.new(uvn.outputs["UV"], tex.inputs["Vector"])
nt.links.new(tex.outputs["Color"], emi.inputs["Color"])
nt.links.new(emi.outputs["Emission"], out.inputs["Surface"])


def make_camera(name, loc, look_at, lens=32.0):
    bpy.ops.object.camera_add(location=loc)
    cam = bpy.context.active_object
    cam.name = name
    cam.data.lens = lens
    cam.data.clip_start = 0.05
    cam.data.clip_end = 100.0
    d = Vector(look_at) - Vector(loc)
    cam.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
    return cam


hero = make_camera("HeroCam", (3.0, 5.0, 2.0), (3.0, 0.0, 0.9), lens=32.0)
bpy.context.scene.camera = hero


def add_plane(name, loc, rot, size_x, size_y, subdiv=4):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc, rotation=rot)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (size_x, size_y, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.uv_layers.new(name="UVProject")
    mod = ob.modifiers.new("Subdiv", "SUBSURF")
    mod.subdivision_type = "SIMPLE"
    mod.levels = subdiv
    up = ob.modifiers.new("UVProject", "UV_PROJECT")
    up.projector_count = 1
    up.projectors[0].object = hero
    up.aspect_x = IW
    up.aspect_y = IH
    up.scale_x = 1.0
    up.scale_y = 1.0
    up.uv_layer = "UVProject"
    ob.data.materials.append(mat)
    return ob


def add_box(name, loc, size, subdiv=2):
    bpy.ops.mesh.primitive_cube_add(size=1.0, location=loc)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (size[0], size[1], size[2])
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.uv_layers.new(name="UVProject")
    mod = ob.modifiers.new("Subdiv", "SUBSURF")
    mod.subdivision_type = "SIMPLE"
    mod.levels = subdiv
    up = ob.modifiers.new("UVProject", "UV_PROJECT")
    up.projector_count = 1
    up.projectors[0].object = hero
    up.aspect_x = IW
    up.aspect_y = IH
    up.scale_x = 1.0
    up.scale_y = 1.0
    up.uv_layer = "UVProject"
    ob.data.materials.append(mat)
    return ob


# --- room shell (CORRECTED rotations) ---
# back wall: vertical at Y=0, X 0-6, Z 0-3
add_plane("BackWall", (3.0, 0.0, 1.5), (math.radians(-90), 0.0, 0.0), 6.0, 3.0)
# left wall: vertical at X=0, Y 0-5, Z 0-3 (size_x=3 -> world Z, size_y=5 -> world Y)
add_plane("LeftWall", (0.0, 2.5, 1.5), (0.0, math.radians(90), 0.0), 3.0, 5.0)
# right wall: vertical at X=6
add_plane("RightWall", (6.0, 2.5, 1.5), (0.0, math.radians(-90), 0.0), 3.0, 5.0)
# floor: horizontal at Z=0
add_plane("Floor", (3.0, 2.5, 0.0), (0.0, 0.0, 0.0), 6.0, 5.0)
# ceiling: horizontal at Z=3
add_plane("Ceiling", (3.0, 2.5, 3.0), (0.0, 0.0, 0.0), 6.0, 5.0)

# --- foreground / mid cards (parallax carriers) ---
# desk: top horizontal at Z 0.75, front vertical at Y 2.0
add_plane("DeskTop", (1.25, 1.3, 0.75), (0.0, 0.0, 0.0), 1.9, 1.4)
add_plane("DeskFront", (1.25, 2.0, 0.375), (math.radians(-90), 0.0, 0.0), 1.9, 0.75)
# plush shelves on left wall (box sticking out 0.5m from the wall)
add_box("Shelves", (0.25, 2.15, 1.45), (0.5, 2.7, 2.3))
# bean bag, centre-right, mid-room
add_box("BeanBag", (4.5, 1.5, 0.25), (1.4, 1.4, 0.5))
# wig stands, back wall
add_box("WigStands", (2.5, 0.25, 1.5), (1.4, 0.5, 0.6))
# plush pile, right side
add_box("PlushPileR", (5.55, 2.5, 0.6), (0.7, 2.0, 1.2))
# hanging mobiles (VERTICAL cards facing the camera — they hang, they don't lie flat)
for i, (x, y) in enumerate([(1.2, 2.2), (2.6, 3.0), (3.8, 2.4), (5.0, 3.2)]):
    add_plane(f"Mobile{i+1}", (x, y, 2.2), (math.radians(-90), 0.0, 0.0), 0.45, 0.45, subdiv=1)

# --- verify geometry: print world-space bounds of every plane ---
for name in ("BackWall", "LeftWall", "RightWall", "Floor", "Ceiling",
             "DeskTop", "DeskFront"):
    ob = bpy.data.objects[name]
    bb = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    xs = [v.x for v in bb]
    ys = [v.y for v in bb]
    zs = [v.z for v in bb]
    print(f"GEOM {name}: X {min(xs):.2f}-{max(xs):.2f} "
          f"Y {min(ys):.2f}-{max(ys):.2f} Z {min(zs):.2f}-{max(zs):.2f}")

# --- render settings: EEVEE, plate aspect 2.33:1 ---
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 960
scene.render.resolution_y = 412
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.render.filepath = WORKDIR + "/renders/hero_v2.png"
scene.eevee.taa_render_samples = 8
scene.view_settings.view_transform = "Standard"

bpy.ops.wm.save_as_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
bpy.ops.render.render(write_still=True)
print("HERO V2 RENDER DONE:", scene.render.filepath)
