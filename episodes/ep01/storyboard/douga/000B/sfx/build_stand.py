"""Build the Quezada Stand light-body in Blender (Grease Pencil + cel emission shader).

Reference: demo-ai/stand-04 (752x752). Trace data: trace/trace.json + trace/plate.png.
Coordinate map: pixel (px,py) -> Blender ((px-376)/100, (376-py)/100, z). Frame = 7.52 units.
Camera: ortho 7.52 at (0,0,10). EEVEE, Standard view transform.

Structure:
  Collection "Plate"  : emission plane with the clean Quezada plate (stands removed).
  Collection "Stands" : per-stand mesh (cel shader) + Grease Pencil outline/wisp/eye
                        traces parented to the mesh (so the wisp scale follows).
  View layers: "Plate" (stands excluded), "Stands" (plate excluded, film transparent).
  Compositor: Stands layer -> Glare (Fog Glow, gentle) -> Alpha Over Plate layer.

Animation (48f, 4 stages x 12f): mesh material opacity + emission strength + object
scale, and GP layer opacity, keyframed per stage. Blue manifests stages 1-4,
red is absent in stage 1 and manifests stages 2-4.
"""
import json, math, os, sys
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

BASE = "/home/hatch/workspace/_sfx-powers-pullin-20261112/demo-blender"
TRACE = json.load(open(f"{BASE}/trace/trace.json"))
GLOW_MIX = float(os.environ.get("GLOW_MIX", "0.15"))
GLOW_SIZE = int(os.environ.get("GLOW_SIZE", "4"))
TEST_FRAME = int(os.environ.get("TEST_FRAME", "0"))  # 0 = full 48f animation
RES_PCT = int(os.environ.get("RES_PCT", "100"))

# ---------------------------------------------------------------- scene
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 752
sc.render.resolution_y = 752
sc.render.resolution_percentage = RES_PCT
sc.render.film_transparent = False
sc.view_settings.view_transform = 'Standard'
sc.view_settings.look = 'None'
sc.frame_start = 1
sc.frame_end = 48
sc.render.fps = 24
sc.eevee.taa_render_samples = 16
sc.world = bpy.data.worlds.new("World")
sc.world.color = (0.0, 0.0, 0.0)

def px_to_bl(px, py, z=0.0):
    return ((px - 376.0) / 100.0, (376.0 - py) / 100.0, z)

# camera
cam = bpy.data.cameras.new("Cam")
cam.type = 'ORTHO'
cam.ortho_scale = 7.52
cam.clip_end = 100.0
co = bpy.data.objects.new("Cam", cam)
bpy.context.collection.objects.link(co)
co.location = (0, 0, 10)
sc.camera = co

# collections
coll_plate = bpy.data.collections.new("Plate")
coll_stands = bpy.data.collections.new("Stands")
sc.collection.children.link(coll_plate)
sc.collection.children.link(coll_stands)

# ---------------------------------------------------------------- plate
bpy.ops.mesh.primitive_plane_add(size=7.52, location=(0, 0, -0.2))
plate_ob = bpy.context.object
plate_ob.name = "QuezadaPlate"
for c in list(plate_ob.users_collection):
    c.objects.unlink(plate_ob)
coll_plate.objects.link(plate_ob)
mat_plate = bpy.data.materials.new("PlateMat")
mat_plate.use_nodes = True
nt = mat_plate.node_tree
nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputMaterial")
em = nt.nodes.new("ShaderNodeEmission")
em.inputs["Color"].default_value = (1, 1, 1, 1)
em.inputs["Strength"].default_value = 1.0
tex = nt.nodes.new("ShaderNodeTexImage")
tex.image = bpy.data.images.load(f"{BASE}/trace/plate.png")
nt.links.new(tex.outputs["Color"], em.inputs["Color"])
nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
plate_ob.data.materials.append(mat_plate)

# ---------------------------------------------------------------- stand colours
STANDS = {
    "blue": {"bright": (0.10, 0.45, 1.0), "deep": (0.0, 0.10, 0.55),
             "line": (0.20, 0.60, 1.0, 1.0), "chest": (130, 380)},
    "red":  {"bright": (1.0, 0.08, 0.05), "deep": (0.45, 0.0, 0.02),
             "line": (1.0, 0.15, 0.10, 1.0), "chest": (580, 380)},
}

def make_cel_material(name, bright, deep):
    """Diffuse(white, lit by point light) -> Shader to RGB -> ColorRamp(3 bands) -> Emission."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")          # opacity: Emission vs Transparent
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0
    cr.elements[0].color = (*deep, 1.0)                 # deep edge colour (dim)
    cr.elements[1].position = 0.30
    cr.elements[1].color = (*bright, 1.0)              # bright spectral colour
    el = cr.elements.new(0.65)
    el.color = (1.0, 1.0, 1.0, 1.0)                     # white core (brightest)
    srgb = nt.nodes.new("ShaderNodeShaderToRGB")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(diff.outputs["BSDF"], srgb.inputs["Shader"])
    nt.links.new(srgb.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], mix.inputs[1])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    mix.inputs[0].default_value = 1.0                  # fully opaque
    return m, mix, em

def mesh_from_contour(name, pts_px, z):
    """Flat filled mesh from a 2D contour (pixel coords). Returns object; origin at centroid."""
    pts = [px_to_bl(px, py, 0.0) for px, py in pts_px]
    cx = sum(p[0] for p in pts) / len(pts)
    cy = sum(p[1] for p in pts) / len(pts)
    verts = [(p[0] - cx, p[1] - cy, 0.0) for p in pts]
    tris = tessellate_polygon([[Vector((v[0], v[1], 0.0)) for v in verts]])
    faces = [tuple(t) for t in tris]
    me = bpy.data.meshes.new(name + "Mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = (cx, cy, z)
    return ob

def add_gp_stroke(drawing, pts_bl, radius, cyclic=True):
    drawing.add_strokes([len(pts_bl)])
    st = drawing.strokes[-1]
    for p, co in zip(st.points, pts_bl):
        p.position = co
        p.radius = radius
        p.opacity = 1.0
    st.cyclic = cyclic
    drawing.tag_positions_changed()
    return st

stand_obs = {}
for sname, cfg in STANDS.items():
    t = TRACE[sname]
    # --- mesh body ---
    mob = mesh_from_contour("Stand_" + sname, t["contour"], 0.05)
    coll_stands.objects.link(mob)
    mat, mix_node, em_node = make_cel_material("StandMat_" + sname, cfg["bright"], cfg["deep"])
    mob.data.materials.append(mat)
    # point light in front of the chest -> radial cel bands via Shader-to-RGB
    lx, ly = px_to_bl(*cfg["chest"], 0.0)[:2]
    ld = bpy.data.lights.new("ChestLight_" + sname, type='POINT')
    ld.energy = 40.0
    ld.shadow_soft_size = 0.5
    lo = bpy.data.objects.new("ChestLight_" + sname, ld)
    lo.location = (lx, ly, 1.4)
    coll_stands.objects.link(lo)
    # --- Grease Pencil trace (outline + wisps + eyes), parented to the mesh ---
    gp = bpy.data.grease_pencils.new("GP_" + sname)
    gob = bpy.data.objects.new("GP_" + sname, gp)
    coll_stands.objects.link(gob)
    mat_line = bpy.data.materials.new("GPLine_" + sname)
    bpy.data.materials.create_gpencil_data(mat_line)
    mat_line.use_nodes = False
    mat_line.grease_pencil.color = cfg["line"]
    mat_line.grease_pencil.fill_color = cfg["line"]
    mat_white = bpy.data.materials.new("GPEyes_" + sname)
    bpy.data.materials.create_gpencil_data(mat_white)
    mat_white.use_nodes = False
    mat_white.grease_pencil.color = (1.0, 1.0, 1.0, 1.0)
    mat_white.grease_pencil.fill_color = (1.0, 1.0, 1.0, 1.0)
    gp.materials.append(mat_line)
    gp.materials.append(mat_white)
    # parent GP to mesh so the wisp scale follows (mesh origin = centroid, scale 1 now)
    # NOTE: matrix_world is STALE (identity) until the depsgraph evaluates -- without
    # an update the parent-inverse is identity and the GP renders shifted by the
    # centroid (eyes off-frame, outlines misaligned). Force the update first.
    bpy.context.view_layer.update()
    gob.parent = mob
    gob.matrix_parent_inverse = mob.matrix_world.inverted()
    print("PARENT-INV", sname, "mesh loc:", tuple(round(v,3) for v in mob.location),
          "inv loc:", tuple(round(v,3) for v in gob.matrix_parent_inverse.translation))
    # layers: outline (contour), wisps, eyes
    lay_out = gp.layers.new("Outline")
    lay_out.use_lights = False
    fr = lay_out.frames.new(1)
    # GP points stay in WORLD coords (z=0.08, just in front of the mesh at z=0.05):
    # parent-inverse is the mesh matrix inverse, so world coords render in place
    # and the mesh scale animation scales the GP about the same centroid.
    contour_bl = [px_to_bl(px, py, 0.08) for px, py in t["contour"]]
    st = add_gp_stroke(fr.drawing, contour_bl, 0.022, cyclic=True)
    st.material_index = 0
    lay_wisp = gp.layers.new("Wisps")
    lay_wisp.use_lights = False
    frw = lay_wisp.frames.new(1)
    for w in t["wisps"]:
        wpts = [px_to_bl(px, py, 0.08) for px, py in w]
        st = add_gp_stroke(frw.drawing, wpts, 0.014, cyclic=True)
        st.material_index = 0
    lay_eye = gp.layers.new("Eyes")
    lay_eye.use_lights = False
    fre = lay_eye.frames.new(1)
    for (ex, ey) in t["eyes"]:
        exb, eyb, _ = px_to_bl(ex, ey, 0.08)
        st = add_gp_stroke(fre.drawing,
                           [(exb - 0.14, eyb, 0.08), (exb, eyb, 0.08), (exb + 0.14, eyb, 0.08)],
                           0.035, cyclic=False)
        st.material_index = 1
    stand_obs[sname] = {"mesh": mob, "mat": mat, "mix": mix_node, "em": em_node,
                        "gp": gob, "layers": [lay_out, lay_wisp, lay_eye]}

# ---------------------------------------------------------------- animation
# (frame, blue_op, blue_em, blue_scale, red_op, red_em, red_scale)
KEYS = [
    (1,  0.15, 0.32, 0.55,  0.00, 0.32, 0.55),
    (12, 0.35, 0.48, 0.72,  0.00, 0.32, 0.55),
    (13, 0.45, 0.56, 0.78,  0.15, 0.32, 0.60),
    (24, 0.65, 0.72, 0.88,  0.40, 0.56, 0.80),
    (25, 0.80, 0.88, 0.94,  0.60, 0.72, 0.88),
    (36, 0.92, 1.04, 0.98,  0.85, 0.96, 0.96),
    (37, 0.97, 1.12, 1.00,  0.95, 1.12, 1.00),
    (48, 1.00, 1.20, 1.00,  1.00, 1.20, 1.00),
]
for (f, bop, bem, bsc, rop, rem, rsc) in KEYS:
    for sname, (op, em, sc_) in (("blue", (bop, bem, bsc)), ("red", (rop, rem, rsc))):
        o = stand_obs[sname]
        o["mix"].inputs[0].default_value = 1.0 - op
        o["mix"].inputs[0].keyframe_insert("default_value", frame=f)
        o["em"].inputs["Strength"].default_value = em
        o["em"].inputs["Strength"].keyframe_insert("default_value", frame=f)
        o["mesh"].scale = (sc_, sc_, sc_)
        o["mesh"].keyframe_insert("scale", frame=f)
        for lay in o["layers"]:
            lay.opacity = op
            lay.keyframe_insert("opacity", frame=f)

# ---------------------------------------------------------------- view layers + compositor
def set_exclude(vl, coll_name, exclude):
    def walk(lc):
        if lc.collection.name == coll_name:
            lc.exclude = exclude
            return True
        for ch in lc.children:
            if walk(ch):
                return True
        return False
    walk(vl.layer_collection)

vl_plate = sc.view_layers[0]
vl_plate.name = "Plate"
set_exclude(vl_plate, "Stands", True)
vl_stands = sc.view_layers.new("Stands")
set_exclude(vl_stands, "Plate", True)
vl_stands.use_sky = False
sc.render.film_transparent = True   # stands layer needs alpha; plate layer is opaque anyway

sc.use_nodes = True
tree = bpy.data.node_groups.new("StandComp", "CompositorNodeTree")
sc.compositing_node_group = tree
rl_plate = tree.nodes.new("CompositorNodeRLayers")
rl_plate.layer = "Plate"
rl_stands = tree.nodes.new("CompositorNodeRLayers")
rl_stands.layer = "Stands"
glare = tree.nodes.new("CompositorNodeGlare")
glare.inputs["Type"].default_value = 'Fog Glow'
glare.inputs["Threshold"].default_value = 0.7
glare.inputs["Size"].default_value = GLOW_SIZE
glare.inputs["Strength"].default_value = GLOW_MIX
over = tree.nodes.new("CompositorNodeAlphaOver")
comp = tree.nodes.new("NodeGroupOutput")
tree.interface.new_socket(name="Image", socket_type="NodeSocketColor", in_out="OUTPUT")
tree.links.new(rl_plate.outputs["Image"], over.inputs["Background"])
tree.links.new(rl_stands.outputs["Image"], glare.inputs["Image"])
tree.links.new(glare.outputs["Image"], over.inputs["Foreground"])
tree.links.new(over.outputs["Image"], comp.inputs["Image"])

# ---------------------------------------------------------------- save + render
os.makedirs(f"{BASE}/frames", exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{BASE}/quezada-stand-blender-v1.blend")
sc.render.filepath = f"{BASE}/frames/frame_"
if TEST_FRAME:
    sc.frame_start = TEST_FRAME
    sc.frame_end = TEST_FRAME
    sc.render.filepath = f"{BASE}/frames/test_f{TEST_FRAME:02d}_glow{GLOW_MIX}_"
    bpy.ops.render.render(animation=True)
    print("TEST FRAME RENDERED:", TEST_FRAME)
else:
    bpy.ops.render.render(animation=True)
    print("FULL ANIMATION RENDERED")
print("GLOW_MIX:", GLOW_MIX, "GLOW_SIZE:", GLOW_SIZE)
