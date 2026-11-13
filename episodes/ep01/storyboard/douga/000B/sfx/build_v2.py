"""Build Quezada SHUGOREI Blender V2 — real rig motion + NIGI-MITAMA + ARA-MITAMA.

Canon (owner 11:55 CT Nov 12): SHUGOREI (guardian spirits). Blue = NIGI-MITAMA
(NIGI, protector). Red = ARA-MITAMA (ARA, rage). Never "Stands".

Base: DG_QUEZADA_PUPPET_v10.blend (bone-parented cutout puppet, already rigged).
Beat (CUT 101 P-016/P-017, 120f @24fps, 1280x1280): Quezada points at the mirror
-> NIGI forms inside the mirror -> ARA forms looming behind him -> both point
with him at the mirror -> hero hold.

Mapping: trace px (752 image) -> Blender gx=(376-px)/100, gy=(376-py)/100
(x-flipped for the puppet camera: +X = viewer's left). ARA contour is pre-mirrored
in image space (px -> 752-px) so BOTH shugorei point -X (viewer's right, mirror).

Shugorei method (from V1, adapted): flat tessellated contour mesh + cel shader
(Diffuse -> ShaderToRGB -> ColorRamp 3-band -> Emission, white stop 0.75) +
Grease Pencil outline/wisps/eyes parented to the mesh + chest point light on the
CAMERA side + 2 view layers + compositor Glare (Fog Glow, Threshold 0.7, gentle).
No arm shape key (GP outline would not follow the deform) — the figure LEANS
into the point instead (rotation z -0.35 -> 0 while forming).
"""
import json, math, os
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

WORK = "/home/hatch/workspace/_quezada-stand-blender-v2-20261112"
V10 = "/home/hatch/workspace/_guys-rigs-recut-20261111/rebuild/DG_QUEZADA_PUPPET_v10.blend"
TRACE = json.load(open("/home/hatch/workspace/_sfx-powers-pullin-20261112/demo-blender/trace/trace.json"))
PLATE_IMG = f"{WORK}/refs/room-bg-square.png"  # 1280x1280 center crop (x320-1600) of the 1920x1280 gen; drops the far-left mirror + far-right plant, keeps bed/window/desk undistorted
TEST_FRAME = int(os.environ.get("TEST_FRAME", "0"))
RES_PCT = int(os.environ.get("RES_PCT", "100"))
BUILD_ONLY = os.environ.get("BUILD_ONLY", "0") == "1"  # save .blend, skip render (low-memory)
CHEST_ENERGY = float(os.environ.get("CHEST_ENERGY", "8"))  # V1 400@1.4 saturated the small V2 figure; 8@0.4 targets a chest-sized white core

# ---------------------------------------------------------------- open v10 puppet
bpy.ops.wm.open_mainfile(filepath=V10)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.resolution_x = 1280
sc.render.resolution_y = 1280
sc.render.resolution_percentage = RES_PCT
sc.render.fps = 24
sc.frame_start = 1
sc.frame_end = 120
sc.eevee.taa_render_samples = 16
sc.view_settings.view_transform = 'Standard'
sc.view_settings.look = 'None'
# World near-black: the v10 world is light grey and its ambient floods the cel
# Diffuse -> ShaderToRGB saturates -> the shugorei render as all-white blobs.
# (V1 set the world to black for the same reason.)
if sc.world is None:
    sc.world = bpy.data.worlds.new("World")
sc.world.color = (0.02, 0.02, 0.02)

rig = bpy.data.objects["RIG"]
pup = bpy.data.objects["PUPPET"]
cam = bpy.data.objects["CAM"]

# unassign the poses library action so it cannot fight V2 keys
if rig.animation_data and rig.animation_data.action:
    print("UNASSIGN ACTION:", rig.animation_data.action.name)
    rig.animation_data.action = None

# camera: puppet convention, wider frame for the mirror staging
cam.location = (0, 1.03, -4.5)
cam.rotation_euler = (0, math.pi, 0)
cam.data.type = 'ORTHO'
cam.data.ortho_scale = 2.6
cam.data.clip_end = 100.0
sc.camera = cam

# shift Quezada to the viewer's left (+X); mirror + ARA own the right/left edges
pup.location.x = 0.45
pup.keyframe_insert("location", frame=1)
pup.keyframe_insert("location", frame=120)

# hide construction / replaced pieces (never delete — bad-pieces rule).
# NOTE: the FX ghost meshes (and some GP overlays) have DRIVERS on hide_render
# (expr '(V != 0)' — visible when VIEW==0). A plain hide_render=True is
# overridden by the driver at render time, so the ghosts kept showing (the
# red wisps + far-left blue ghost in f48). Remove the drivers first.
for name in ["DG_QUEZADA_FX_STAND_BLUE", "DG_QUEZADA_FX_STAND_RED",
             "GP_FRAME_GUIDES", "GP_OVERLAY_V10",
             "GP_BK_BODY", "GP_BK_EYES", "GP_BK_MOUTH",
             "GP_TQ_BODY", "GP_TQ_EYES", "GP_TQ_MOUTH",
             "WGT_BOX", "WGT_CIRCLE", "WGT_CONE"]:
    ob = bpy.data.objects.get(name)
    if ob:
        if ob.animation_data:
            for dpath in ("hide_render", "hide_viewport"):
                drv = ob.animation_data.drivers.find(dpath)
                if drv:
                    ob.animation_data.drivers.remove(drv)
                    print("REMOVED DRIVER:", name, dpath)
        ob.hide_render = True
        ob.hide_viewport = True
        print("HIDE:", name)

# ---------------------------------------------------------------- collections: Stage + Shugorei
coll_stage = bpy.data.collections.new("Stage")
coll_shug = bpy.data.collections.new("Shugorei")
sc.collection.children.link(coll_stage)
sc.collection.children.link(coll_shug)
master = sc.collection
moved = []
for ob in list(master.objects):
    master.objects.unlink(ob)
    coll_stage.objects.link(ob)
    moved.append(ob.name)
print(f"MOVED {len(moved)} objects into Stage")

def map_px(px, py):
    """trace pixel -> Blender (x-flipped for the puppet camera)."""
    return ((376.0 - px) / 100.0, (376.0 - py) / 100.0)

def emission_mat(name, color, strength=1.0):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (*color, 1.0)
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs["Emission"], out.inputs["Surface"])
    return m

def add_plane(name, coll, loc, sx, sy, mat):
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=loc)
    ob = bpy.context.object
    ob.name = name
    ob.scale = (sx, sy, 1.0)
    ob.data.materials.append(mat)
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)
    return ob

# ---------------------------------------------------------------- white void (owner 15:10 CT Nov 12)
# WHITE-VOID LANGUAGE: Quezada's scenes are a WHITE VOID (FMA Gate/Truth white
# void / Hyperbolic Time Chamber feel) — Quezada B&W + pink shirt + black +
# red/blue shugorei on WHITE. The B&W manga room plate is GONE (replaced).
# The mirror frame + glass STAY (the beat's object, he points at it), NIGI
# inside the mirror, ARA behind/beside him. Dimension comes from the layered
# depths: void plane z+0.5, mirror z+0.12/+0.10, guardians z+0.05, Quezada z~0.
# Pure white emission plane (no image texture) so the cel shader behaviour is
# unchanged (world stays near-black — the cel Diffuse must not flood).
add_plane("WhiteVoid", coll_stage, (0, 1.03, 0.5), 2.6, 2.6,
          emission_mat("WhiteVoidMat", (1.0, 1.0, 1.0)))
print("WHITE VOID: white plane at (0,1.03,+0.5) 2.6x2.6 (room plate REMOVED)")

# ---------------------------------------------------------------- mirror (measured rect, viewer's right)
# frame x[-1.26,-0.38] y[0.14,2.12] ; glass x[-1.22,-0.42] y[0.18,2.08]
# (z: frame/glass sit behind the guardians, in front of the plate)
add_plane("MirrorFrame", coll_stage, (-0.82, 1.13, 0.12), 0.88, 1.98,
          emission_mat("MirrorFrameMat", (0.06, 0.06, 0.06)))
add_plane("MirrorGlass", coll_stage, (-0.82, 1.13, 0.10), 0.80, 1.90,
          emission_mat("MirrorGlassMat", (0.80, 0.80, 0.80)))
print("MIRROR: frame+glass at x=-0.82 y=1.13 z=+0.12/+0.10")

# ---------------------------------------------------------------- shugorei
SHUGOREI = {
    "Nigi": {"trace": "blue", "mirror": False,
             "bright": (0.10, 0.45, 1.0), "deep": (0.0, 0.10, 0.55),
             "line": (0.20, 0.60, 1.0, 1.0),
             "target": (-0.82, 1.13, 0.05), "scale": 0.25},
    "Ara":  {"trace": "red", "mirror": True,
             "bright": (1.0, 0.08, 0.05), "deep": (0.45, 0.0, 0.02),
             "line": (1.0, 0.15, 0.10, 1.0),
             # ARA OVERLAP FIX (measured from trace + f72/f120 gate frames):
             # red contour mapped gx 0.35-3.64 (half-width 1.645), centroid 2.14.
             # Old target (1.00,1.15) scale 0.30 -> span x 0.51-1.49, which
             # covered Quezada's head (world x ~0.16-0.49) AND clipped the
             # frame edge (ortho +-1.3). New: scale 0.20 -> half-width 0.33,
             # target x 1.02 -> span 0.69-1.35: right edge clears his head by
             # ~0.20, left wisp tip barely kisses the frame edge (0.05 clip).
             "target": (1.02, 1.15, 0.05), "scale": 0.20},
}

def make_cel_material(name, bright, deep):
    """V1 recipe: Diffuse(white, lit by chest light) -> ShaderToRGB -> ColorRamp -> Emission.
    Ramp: 0=deep, 0.30=bright, 0.75=white core. Mix Shader Fac = 1-opacity."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    mix = nt.nodes.new("ShaderNodeMixShader")
    transp = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = 1.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    cr = ramp.color_ramp
    cr.elements[0].position = 0.0
    cr.elements[0].color = (*deep, 1.0)
    cr.elements[1].position = 0.30
    cr.elements[1].color = (*bright, 1.0)
    el = cr.elements.new(0.75)
    el.color = (1.0, 1.0, 1.0, 1.0)
    srgb = nt.nodes.new("ShaderNodeShaderToRGB")
    diff = nt.nodes.new("ShaderNodeBsdfDiffuse")
    diff.inputs["Color"].default_value = (1.0, 1.0, 1.0, 1.0)
    nt.links.new(diff.outputs["BSDF"], srgb.inputs["Shader"])
    nt.links.new(srgb.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], mix.inputs[1])
    nt.links.new(transp.outputs["BSDF"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], out.inputs["Surface"])
    mix.inputs[0].default_value = 1.0
    return m, mix, em

def mesh_from_contour(name, pts_mapped):
    """Flat filled mesh from mapped 2D points. Origin at centroid."""
    cx = sum(p[0] for p in pts_mapped) / len(pts_mapped)
    cy = sum(p[1] for p in pts_mapped) / len(pts_mapped)
    verts = [(p[0] - cx, p[1] - cy, 0.0) for p in pts_mapped]
    tris = tessellate_polygon([[Vector((v[0], v[1], 0.0)) for v in verts]])
    faces = [tuple(t) for t in tris]
    me = bpy.data.meshes.new(name + "Mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    ob.location = (cx, cy, 0.0)
    return ob, (cx, cy)

def add_gp_stroke(drawing, pts, radius, cyclic=True):
    drawing.add_strokes([len(pts)])
    st = drawing.strokes[-1]
    for p, co in zip(st.points, pts):
        p.position = co
        p.radius = radius
        p.opacity = 1.0
    st.cyclic = cyclic
    drawing.tag_positions_changed()
    return st

shug_obs = {}
for sname, cfg in SHUGOREI.items():
    t = TRACE[cfg["trace"]]
    # mirror the red contour in image space so ARA points -X like NIGI
    def mir(p):
        return (752 - p[0], p[1]) if cfg["mirror"] else (p[0], p[1])
    contour_px = [mir(p) for p in t["contour"]]
    eyes_px = [mir((ex, ey)) for ex, ey in t["eyes"]]
    wisps_px = [[mir(p) for p in w] for w in t["wisps"]]
    contour_m = [map_px(px, py) for px, py in contour_px]
    eyes_m = [map_px(px, py) for px, py in eyes_px]
    wisps_m = [[map_px(px, py) for px, py in w] for w in wisps_px]
    tx, ty, tz = cfg["target"]
    fs = cfg["scale"]

    # --- mesh body (origin at centroid, placed at target, final scale) ---
    mob, (cx, cy) = mesh_from_contour("Shugorei_" + sname, contour_m)
    mob.location = (tx, ty, tz)
    mob.scale = (fs, fs, fs)
    coll_shug.objects.link(mob)
    mat, mix_node, em_node = make_cel_material("Cel_" + sname, cfg["bright"], cfg["deep"])
    mob.data.materials.append(mat)
    # chest light: CAMERA side (-Z), distance/energy scaled from V1 (400 @ 1.4)
    ld = bpy.data.lights.new("ChestLight_" + sname, type='POINT')
    ld.energy = CHEST_ENERGY
    ld.shadow_soft_size = 0.5
    lo = bpy.data.objects.new("ChestLight_" + sname, ld)
    lo.location = (tx, ty - 0.08, tz - 0.40)
    coll_shug.objects.link(lo)
    print(f"SHUGOREI {sname}: centroid=({cx:.2f},{cy:.2f}) target=({tx},{ty},{tz}) scale={fs} "
          f"light=({tx},{ty-0.08:.2f},{tz-0.40:.2f})")

    # --- Grease Pencil traces, parented to the mesh (V1 recipe) ---
    gp = bpy.data.grease_pencils.new("GP_" + sname)
    gob = bpy.data.objects.new("GP_" + sname, gp)
    coll_shug.objects.link(gob)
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
    bpy.context.view_layer.update()
    gob.parent = mob
    gob.matrix_parent_inverse = mob.matrix_world.inverted()
    print("PARENT-INV", sname, "mesh loc:", tuple(round(v, 3) for v in mob.location),
          "inv loc:", tuple(round(v, 3) for v in gob.matrix_parent_inverse.translation))
    # GP points in WORLD coords (parent-inverse maps them in place); z = mesh - 0.03
    # (camera side). CRITICAL: the mesh is at scale fs, so the GP points must be
    # target + fs*(mapped - centroid) — NOT the full-size mapped coords (that
    # was the f48 bug: the outline rendered as a separate line off to the side).
    # Radii scaled by frame ratio 2.6/7.52 from V1.
    off = (tx - cx, ty - cy)
    lay_out = gp.layers.new("Outline")
    lay_out.use_lights = False
    fr = lay_out.frames.new(1)
    contour_w = [(tx + fs * (p[0] - cx), ty + fs * (p[1] - cy), tz - 0.03) for p in contour_m]
    st = add_gp_stroke(fr.drawing, contour_w, 0.007, cyclic=True)
    st.material_index = 0
    lay_wisp = gp.layers.new("Wisps")
    lay_wisp.use_lights = False
    frw = lay_wisp.frames.new(1)
    for w in wisps_m:
        wpts = [(tx + fs * (p[0] - cx), ty + fs * (p[1] - cy), tz - 0.03) for p in w]
        st = add_gp_stroke(frw.drawing, wpts, 0.005, cyclic=True)
        st.material_index = 0
    lay_eye = gp.layers.new("Eyes")
    lay_eye.use_lights = False
    fre = lay_eye.frames.new(1)
    for (exb, eyb) in eyes_m:
        exw, eyw = tx + fs * (exb - cx), ty + fs * (eyb - cy)
        # half-length 0.030 (not 0.048): the two eyes are only 0.10 apart
        # centre-to-centre, so 0.048 slits merged into one dash (f48 gate).
        # 0.030 gives two distinct slits with a visible gap, like the AI demo.
        st = add_gp_stroke(fre.drawing,
                           [(exw - 0.030, eyw, tz - 0.03), (exw, eyw, tz - 0.03),
                            (exw + 0.030, eyw, tz - 0.03)],
                           0.010, cyclic=False)
        st.material_index = 1
    shug_obs[sname] = {"mesh": mob, "mix": mix_node, "em": em_node,
                       "layers": [lay_out, lay_wisp, lay_eye],
                       "target": (tx, ty, tz), "scale": fs}

# ---------------------------------------------------------------- puppet animation (120f @24fps)
def bone(name):
    return rig.pose.bones[name]

def rot_key(pb, z, frame):
    pb.rotation_euler = (0, 0, z)
    pb.keyframe_insert("rotation_euler", frame=frame)

def prop_key(pb, prop, value, frame):
    pb[prop] = value
    pb.keyframe_insert(data_path=f'["{prop}"]', frame=frame)

# point arm (-X side): hang -> half-point -> SNAP -> settle -> hold
rot_key(bone("arm_upper.R"), 0.0, 1)
rot_key(bone("arm_upper.R"), -0.6, 12)
rot_key(bone("arm_upper.R"), -1.45, 18)
rot_key(bone("arm_upper.R"), -1.62, 20)   # overshoot (snap)
rot_key(bone("arm_upper.R"), -1.571, 24)  # settle: full point, hold
rot_key(bone("arm_upper.R"), -1.571, 120)
rot_key(bone("arm_fore.R"), 0.0, 1)
rot_key(bone("arm_fore.R"), -0.18, 18)
rot_key(bone("arm_fore.R"), -0.10, 24)
rot_key(bone("arm_fore.R"), -0.10, 120)
rot_key(bone("hand.R"), 0.0, 1)
rot_key(bone("hand.R"), -0.25, 18)
rot_key(bone("hand.R"), -0.12, 24)
rot_key(bone("hand.R"), -0.12, 120)
# other arm (+X side): rests raised -> lowers outward to hang
rot_key(bone("arm_upper.L"), 0.0, 1)
rot_key(bone("arm_upper.L"), -3.14, 24)
rot_key(bone("arm_upper.L"), -3.14, 120)
# head turns toward the mirror, small reaction as NIGI forms
rot_key(bone("head"), 0.0, 1)
rot_key(bone("head"), -0.05, 12)
rot_key(bone("head"), -0.12, 24)
rot_key(bone("head"), -0.10, 48)
rot_key(bone("head"), -0.12, 52)
rot_key(bone("head"), -0.12, 120)
# body turns slightly toward the mirror
rot_key(bone("chest"), 0.0, 1)
rot_key(bone("chest"), -0.06, 24)
rot_key(bone("chest"), -0.06, 120)
# FACE LOCK: f1-24 HALF/REST (focused point); f25 OPEN/O1 (surprise as NIGI
# forms); f73 OPEN/REST (determined, both manifested). Each hold >= 24f.
prop_key(bone("CTRL_EYES"), "EYES", 1, 1)
prop_key(bone("CTRL_EYES"), "EYES", 0, 25)
prop_key(bone("CTRL_EYES"), "EYES", 0, 120)
prop_key(bone("CTRL_MOUTH"), "MOUTH", 1, 1)
prop_key(bone("CTRL_MOUTH"), "MOUTH", 5, 25)
prop_key(bone("CTRL_MOUTH"), "MOUTH", 1, 73)
prop_key(bone("CTRL_MOUTH"), "MOUTH", 1, 120)
# gaze toward the mirror (-X)
gaze = bone("CTRL_GAZE")
gaze.location = (0, 0, 0)
gaze.keyframe_insert("location", frame=1)
gaze.location = (-0.02, 0, 0)
gaze.keyframe_insert("location", frame=12)
gaze.location = (-0.03, 0, 0)
gaze.keyframe_insert("location", frame=24)
gaze.location = (-0.03, 0, 0)
gaze.keyframe_insert("location", frame=120)
print("PUPPET ANIMATION KEYED (120f)")

# ---------------------------------------------------------------- shugorei animation
def shug_key(sname, frames):
    """frames: list of (frame, opacity, emission, form_scale, lean_z)."""
    o = shug_obs[sname]
    tx, ty, tz = o["target"]
    fs = o["scale"]
    for (f, op, em, fsc, lean) in frames:
        o["mix"].inputs[0].default_value = 1.0 - op
        o["mix"].inputs[0].keyframe_insert("default_value", frame=f)
        o["em"].inputs["Strength"].default_value = em
        o["em"].inputs["Strength"].keyframe_insert("default_value", frame=f)
        o["mesh"].scale = (fs * fsc, fs * fsc, fs * fsc)
        o["mesh"].keyframe_insert("scale", frame=f)
        o["mesh"].rotation_euler = (0, 0, lean)
        o["mesh"].keyframe_insert("rotation_euler", frame=f)
        for lay in o["layers"]:
            lay.opacity = op
            lay.keyframe_insert("opacity", frame=f)

# NIGI forms f25-48 (flare as it completes), then drifts + holds
shug_key("Nigi", [
    (24, 0.00, 0.30, 0.55, -0.35),
    (36, 0.60, 0.90, 0.85, -0.15),
    (40, 0.85, 1.50, 0.95, -0.05),   # flare
    (48, 1.00, 1.20, 1.00, 0.00),    # manifested, pointing
    (120, 1.00, 1.20, 1.00, 0.00),
])
# ARA forms f49-72 (flare f60-66), then drifts + holds
shug_key("Ara", [
    (48, 0.00, 0.30, 0.55, -0.35),
    (60, 0.60, 1.00, 0.85, -0.15),
    (66, 0.90, 1.80, 0.95, -0.05),   # flare
    (72, 1.00, 1.20, 1.00, 0.00),    # manifested, pointing
    (120, 1.00, 1.20, 1.00, 0.00),
])
# gentle drift after manifestation (sway, not a slideshow)
for sname, drift in (("Nigi", [(-0.82, 1.13), (-0.80, 1.15), (-0.83, 1.12), (-0.81, 1.14)]),
                     ("Ara", [(1.02, 1.15), (1.05, 1.17), (1.00, 1.14), (1.03, 1.16)])):
    o = shug_obs[sname]
    tz = o["target"][2]
    start = 48 if sname == "Nigi" else 72
    for i, (dx, dy) in enumerate(drift):
        f = start + i * 24
        o["mesh"].location = (dx, dy, tz)
        o["mesh"].keyframe_insert("location", frame=f)
print("SHUGOREI ANIMATION KEYED")

# ---------------------------------------------------------------- view layers + compositor (V1 recipe)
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
set_exclude(vl_plate, "Shugorei", True)
vl_shug = sc.view_layers.new("Shugorei")
set_exclude(vl_shug, "Stage", True)
vl_shug.use_sky = False
sc.render.film_transparent = True

sc.use_nodes = True
tree = bpy.data.node_groups.new("ShugoreiComp", "CompositorNodeTree")
sc.compositing_node_group = tree
rl_plate = tree.nodes.new("CompositorNodeRLayers")
rl_plate.layer = "Plate"
rl_shug = tree.nodes.new("CompositorNodeRLayers")
rl_shug.layer = "Shugorei"
glare = tree.nodes.new("CompositorNodeGlare")
glare.inputs["Type"].default_value = 'Fog Glow'
glare.inputs["Threshold"].default_value = 0.7
glare.inputs["Size"].default_value = 4
glare.inputs["Strength"].default_value = 0.15
over = tree.nodes.new("CompositorNodeAlphaOver")
comp = tree.nodes.new("NodeGroupOutput")
tree.interface.new_socket(name="Image", socket_type="NodeSocketColor", in_out="OUTPUT")
tree.links.new(rl_plate.outputs["Image"], over.inputs["Background"])
tree.links.new(rl_shug.outputs["Image"], glare.inputs["Image"])
tree.links.new(glare.outputs["Image"], over.inputs["Foreground"])
tree.links.new(over.outputs["Image"], comp.inputs["Image"])
print("COMPOSITOR: Plate + (Shugorei -> Glare 0.7/4/0.15) AlphaOver")

# ---------------------------------------------------------------- save + render
os.makedirs(f"{WORK}/frames", exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=f"{WORK}/quezada-guardian-blender-v2.blend")
sc.render.filepath = f"{WORK}/frames/frame_"
if BUILD_ONLY:
    print("BUILD ONLY — .blend saved, render skipped")
elif TEST_FRAME:
    sc.frame_start = TEST_FRAME
    sc.frame_end = TEST_FRAME
    sc.render.filepath = f"{WORK}/frames/test_f{TEST_FRAME:03d}_"
    bpy.ops.render.render(animation=True)
    print("TEST FRAME RENDERED:", TEST_FRAME)
else:
    bpy.ops.render.render(animation=True)
    print("FULL ANIMATION RENDERED")
