# Desk close-up projection setup (second setup, same blend).
# CUT 000D P-009 desk plate (1232x1712, portrait, top-down-ish close-up)
# projected from a TOP-DOWN ORTHOGRAPHIC projector camera onto desk cards.
# Ortho = linear plate-fraction -> desk-coord mapping (no perspective warp).
# Desk-local coords: X 0-1.2 (width), Y 0-1.67 (depth, incl. chair zone at
# the bottom of the plate), Z 0 = desk top. Cards at slightly different
# heights give the parallax for the 000D v2 ending (orbit into the tablet).
# Render: desk hero still + a short pan/zoom test toward the tablet.
import bpy
import math

WORKDIR = "/home/hatch/workspace/_tammy-room-cameramap-20261112"
IMG = WORKDIR + "/plates/desk-v1.png"
bpy.ops.wm.open_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")

# --- new scene ---
scene = bpy.data.scenes.new("DeskSetup")
bpy.context.window.scene = scene

img = bpy.data.images.load(IMG, check_existing=True)
IW, IH = img.size
print("desk plate:", IW, IH, "aspect", IW / IH)

# shadeless material (Emission = 2D look)
mat = bpy.data.materials.new("DeskPlate")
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

# --- top-down ortho projector / hero camera ---
# looks straight down -Z; ortho_scale 1.2 = desk width; height covered 1.67
bpy.ops.object.camera_add(location=(0.6, 0.835, 2.0), rotation=(0.0, 0.0, 0.0))
proj = bpy.context.active_object
proj.name = "DeskProjector"
proj.data.type = "ORTHO"
proj.data.ortho_scale = 1.2
proj.data.clip_start = 0.05
proj.data.clip_end = 10.0
scene.camera = proj

# world: soft pink wash
world = bpy.data.worlds.new("PinkWashDesk")
world.use_nodes = True
bg = world.node_tree.nodes.get("Background")
bg.inputs["Color"].default_value = (0.85, 0.62, 0.62, 1.0)
bg.inputs["Strength"].default_value = 1.0
scene.world = world

def add_card(name, loc, rot, sx, sy, subdiv=2):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc, rotation=rot)
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (sx, sy, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    ob.data.uv_layers.new(name="UVProject")
    mod = ob.modifiers.new("Subdiv", "SUBSURF")
    mod.subdivision_type = "SIMPLE"
    mod.levels = subdiv
    up = ob.modifiers.new("UVProject", "UV_PROJECT")
    up.projector_count = 1
    up.projectors[0].object = proj
    up.aspect_x = IW
    up.aspect_y = IH
    up.scale_x = 1.0
    up.scale_y = 1.0
    up.uv_layer = "UVProject"
    ob.data.materials.append(mat)
    return ob

FLAT = (0.0, 0.0, 0.0)  # plane lying flat (normal +Z) — v1 had (-90,0,0) here,
# which is VERTICAL, not flat (same rotation bug as build_room.py v1).
# A Blender plane primitive already lies in the XY plane (normal +Z);
# rotation (0,0,0) keeps it flat. (-90,0,0) would stand it on edge.
# desk top: X 0-1.2, Y 0-1.2, Z 0
add_card("DeskTop", (0.6, 0.6, 0.0), FLAT, 1.2, 1.2)
# tablet card: plate x 0.15-0.60, y 0.30-0.60 -> X 0.18-0.72, Y 0.50-1.00, Z 0.02
add_card("Tablet", (0.45, 0.75, 0.02), FLAT, 0.54, 0.50)
# diary card: plate x 0.60-0.95, y 0.30-0.55 -> X 0.72-1.14, Y 0.50-0.92, Z 0.02
add_card("Diary", (0.93, 0.71, 0.02), FLAT, 0.42, 0.42)
# phone card: plate x 0.68-0.92, y 0.72-0.92 -> X 0.82-1.10, Y 1.20-1.53, Z 0.03
add_card("Phone", (0.96, 1.365, 0.03), FLAT, 0.28, 0.33)
# pen cup card: plate x 0.05-0.22, y 0.08-0.28 -> X 0.06-0.26, Y 0.13-0.47, Z 0.04
add_card("PenCup", (0.16, 0.30, 0.04), FLAT, 0.20, 0.34)
# chair zone card (flat, bottom of plate): X 0.36-1.08, Y 1.42-1.67, Z 0.01
add_card("ChairZone", (0.72, 1.545, 0.01), FLAT, 0.72, 0.25)

# render settings: portrait, plate aspect 0.72
scene.render.engine = "BLENDER_EEVEE"
scene.render.resolution_x = 720
scene.render.resolution_y = 1000
scene.render.resolution_percentage = 100
scene.render.image_settings.file_format = "PNG"
scene.eevee.taa_render_samples = 8
scene.view_settings.view_transform = "Standard"
scene.render.filepath = WORKDIR + "/renders/desk_hero.png"
bpy.ops.render.render(write_still=True)
print("DESK HERO DONE:", scene.render.filepath)

bpy.ops.wm.save_as_mainfile(filepath=WORKDIR + "/tammy_room_cameramap.blend")
print("DESK SETUP DONE")
