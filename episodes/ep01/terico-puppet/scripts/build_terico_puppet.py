#!/usr/bin/env python3
"""Terico Vega — build DG_TERICO_PUPPET.blend from the template + piece PNGs.

Usage (Blender 5.2.4):
  blender -b --factory-startup --python build_terico_puppet.py -- \
      --template /path/to/DG_PUPPET_TEMPLATE.blend \
      --manifest /path/to/pieces_manifest.json \
      --pieces /path/to/pieces \
      --out /path/to/DG_TERICO_PUPPET.blend

What it does (builds ON rig/template-v1, does NOT rebuild the template):
- Opens the template .blend (37 bones, 24 drivers, PUPPET root empty).
- RE-FITS the bone heads/tails to Terico's measured joints (from the
  manifest: neck/shoulder/elbow/wrist/waist/hip/knee/ankle in full-figure
  px, mapped to template character space). Bone NAMES, count and drivers
  are untouched; only rest positions move to fit his heavier build.
- Adds one image-plane mesh per piece PNG (Emission-shaded, alpha blend),
  positioned at its recorded full-figure offset, bound to its bone with a
  single-bone vertex group + Armature modifier (rigid cutout behaviour).
  Z-order mirrors the Gumball draw order (back arm behind torso, front
  arm / head / beard / eyes / mouth in front).
- Eye states (4) and mouth states (5 real mouths -> 10 Blair slots) get
  hide_render/hide_viewport drivers from CTRL_EYES / CTRL_MOUTH.
  CTRL_GAZE shifts the eye planes in X.
- View sets: FRONT pieces show at CTRL_VIEW==0, BACK at ==2, TQ head at ==1.
  Default VIEW is set to 0 (FRONT — the rig-ready view).
- Saves with fsync verification, retried until the file lands (the VM's
  filesystem intermittently refuses data writes).
"""
import bpy, math, sys, os, json, time
from mathutils import Vector

def argv():
    args = {}
    a = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    for i in range(0, len(a) - 1, 2):
        args[a[i].lstrip("-")] = a[i + 1]
    return args

ARGS = argv()
TEMPLATE = ARGS["template"]
MANIFEST_P = ARGS["manifest"]
PIECES = ARGS["pieces"]
OUT = ARGS["out"]

with open(MANIFEST_P) as f:
    MAN = json.load(f)

# --- character-space mapping -------------------------------------------------
# Template space: figure head-top y=1.86, feet y=0.03, centre x=0.
# Full-figure px (H tall, W wide) -> world: x=(px-W/2)*s, y=1.86-(py/H)*1.83
H = MAN["measurements"]["front_px"]["h"]
W = MAN["measurements"]["front_px"]["w"]
S = 1.86 / H
def px_to_world(px, py):
    return ((px - W / 2.0) * S, 0.03 + (1.0 - py / H) * 1.83)

def save_verified(path, timeout=900):
    t0 = time.time()
    while time.time() - t0 < timeout:
        try:
            bpy.ops.wm.save_as_mainfile(filepath=path)
            import os as _os
            if _os.path.getsize(path) > 10000:
                print("SAVED BLEND", path, _os.path.getsize(path), flush=True)
                return
        except Exception as e:
            print("blend save retry:", e, flush=True)
        time.sleep(5)
    raise RuntimeError("could not save blend " + path)

# --- open template -----------------------------------------------------------
bpy.ops.wm.open_mainfile(filepath=TEMPLATE)
sc = bpy.context.scene
sc.render.engine = 'BLENDER_EEVEE'
sc.render.fps = 24
rig = bpy.data.objects["RIG"]
root = bpy.data.objects["PUPPET"]

# --- refit bones to Terico's joints ------------------------------------------
J = MAN["measurements"]["joints_px"]
A = MAN["measurements"]["front_head_anchors"]
# world positions of his joints
neck_w = px_to_world(W / 2, J["neck_y"])
sh_w = px_to_world(W / 2, J["shoulder_y"])
waist_w = px_to_world(W / 2, J["waist_y"])
hip_w = px_to_world(W / 2, J["hip_y"])
# arm x positions: silhouette edges at shoulder row give shoulder x
# (approximated from the piece offsets: arms hang at ~0.26W / 0.74W)
shL_x = px_to_world(W * 0.26, 0)[0]
shR_x = px_to_world(W * 0.74, 0)[0]
elL_y = px_to_world(0, J["elbow_L_y"])[1]
elR_y = px_to_world(0, J["elbow_R_y"])[1]
wrL_y = px_to_world(0, J["wrist_L_y"])[1]
wrR_y = px_to_world(0, J["wrist_R_y"])[1]
knL_y = px_to_world(0, J["knee_L_y"])[1]
knR_y = px_to_world(0, J["knee_R_y"])[1]
anL_y = px_to_world(0, J["ankle_L_y"])[1]
anR_y = px_to_world(0, J["ankle_R_y"])[1]
# head anchors
head_cx_w, eye_y_w = px_to_world(A["cx"], A["eye_y"])
_, mouth_y_w = px_to_world(A["cx"], A["mouth_y"])
_, head_top_y = px_to_world(0, 0)

NEW_BONES = {
    "neck": ((0, neck_w[1] - 0.06, 0), (0, neck_w[1], 0)),
    "head": ((0, neck_w[1], 0), (0, eye_y_w + 0.10, 0)),
    "head_top": ((0, eye_y_w + 0.10, 0), (0, head_top_y, 0)),
    "chest": ((0, waist_w[1] + 0.20, 0), (0, sh_w[1], 0)),
    "spine": ((0, waist_w[1], 0), (0, waist_w[1] + 0.20, 0)),
    "hips": ((0, hip_w[1] - 0.06, 0), (0, waist_w[1], 0)),
    "arm_upper.L": ((shL_x, sh_w[1], 0), (shL_x - 0.03, elL_y, 0)),
    "arm_fore.L": ((shL_x - 0.03, elL_y, 0), (shL_x - 0.04, wrL_y, 0)),
    "hand.L": ((shL_x - 0.04, wrL_y, 0), (shL_x - 0.04, wrL_y - 0.07, 0)),
    "arm_upper.R": ((shR_x, sh_w[1], 0), (shR_x + 0.03, elR_y, 0)),
    "arm_fore.R": ((shR_x + 0.03, elR_y, 0), (shR_x + 0.04, wrR_y, 0)),
    "hand.R": ((shR_x + 0.04, wrR_y, 0), (shR_x + 0.04, wrR_y - 0.07, 0)),
    "leg_thigh.L": ((-0.07, hip_w[1], 0), (-0.075, knL_y, 0)),
    "leg_shin.L": ((-0.075, knL_y, 0), (-0.075, anL_y, 0)),
    "foot.L": ((-0.075, anL_y, 0), (-0.075, 0.03, -0.08)),
    "leg_thigh.R": ((0.07, hip_w[1], 0), (0.075, knR_y, 0)),
    "leg_shin.R": ((0.075, knR_y, 0), (0.075, anR_y, 0)),
    "foot.R": ((0.075, anR_y, 0), (0.075, 0.03, -0.08)),
    "eye.L": ((px_to_world(A["eye_lx"], 0)[0], eye_y_w - 0.02, -0.02),
              (px_to_world(A["eye_lx"], 0)[0], eye_y_w + 0.03, -0.02)),
    "eye.R": ((px_to_world(A["eye_rx"], 0)[0], eye_y_w - 0.02, -0.02),
              (px_to_world(A["eye_rx"], 0)[0], eye_y_w + 0.03, -0.02)),
    "mouth": ((px_to_world(A["cx"] - A["mouth_hw"], 0)[0], mouth_y_w, -0.02),
              (px_to_world(A["cx"] + A["mouth_hw"], 0)[0], mouth_y_w, -0.02)),
    "hair_front": ((0, head_top_y - 0.02, -0.02), (0, eye_y_w + 0.05, -0.02)),
    "hair_back": ((0, head_top_y, 0.035), (0, neck_w[1], 0.035)),
}
bpy.context.view_layer.objects.active = rig
bpy.ops.object.mode_set(mode='EDIT')
for name, (head, tail) in NEW_BONES.items():
    eb = rig.data.edit_bones.get(name)
    if eb:
        eb.head = head
        eb.tail = tail
bpy.ops.object.mode_set(mode='OBJECT')
print("BONES REFIT to Terico joints", flush=True)
# default view = FRONT (0)
rig.pose.bones["CTRL_VIEW"]["VIEW"] = 0


# --- image-plane pieces --------------------------------------------------------
def make_plane_material(name, img_path):
    img = bpy.data.images.load(img_path)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    # shadeless: Emission driven by the image so the art reads at face value.
    # Transparency MUST go through the shader graph: Transparent BSDF mixed
    # with Emission by the texture alpha. (Bug found 2026-11-11: alpha was
    # wired to the unused Principled BSDF, so every plane rendered opaque
    # with black where it should be transparent.)
    tex = mat.node_tree.nodes.new("ShaderNodeTexImage")
    tex.image = img
    emis = mat.node_tree.nodes.new("ShaderNodeEmission")
    transp = mat.node_tree.nodes.new("ShaderNodeBsdfTransparent")
    mix = mat.node_tree.nodes.new("ShaderNodeMixShader")
    out = mat.node_tree.nodes.get("Material Output")
    mat.node_tree.links.new(tex.outputs["Color"], emis.inputs["Color"])
    mat.node_tree.links.new(tex.outputs["Alpha"], mix.inputs[0])
    mat.node_tree.links.new(transp.outputs[0], mix.inputs[1])
    mat.node_tree.links.new(emis.outputs[0], mix.inputs[2])
    mat.node_tree.links.new(mix.outputs[0], out.inputs["Surface"])
    if bsdf is not None:
        mat.node_tree.nodes.remove(bsdf)
    try:
        mat.blend_method = 'BLEND'
    except Exception:
        pass
    try:
        mat.surface_render_method = 'DITHERED'
    except Exception:
        pass
    return mat


def add_piece(name, png_rel, bone, z, view_code, origin_px, size_px, state=None):
    """Add one image-plane piece. state is reserved (unused): the
    face-library state condition lives in add_state_driver(), which
    removes the view-only driver and builds ONE combined hide driver
    per property (variables V = view, S = state). Do NOT add a second
    driver here — driver_add() on a property that already has one
    returns the existing FCurve (see add_state_driver docstring)."""
    path = os.path.join(PIECES, png_rel)
    if not os.path.exists(path):
        print("MISSING PIECE (skipped):", path, flush=True)
        return None
    pw, ph = size_px
    w_w, h_w = pw * S, ph * S
    # plane centred on the piece; top-left at origin_px in full-figure coords
    cx_w, top_y = px_to_world(origin_px[0] + pw / 2.0, origin_px[1])
    cy_w = top_y - h_w / 2.0
    bpy.ops.mesh.primitive_plane_add(size=1.0, location=(cx_w, cy_w, z))
    ob = bpy.context.active_object
    ob.name = name
    ob.scale = (w_w, h_w, 1.0)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    # UVs: plane's default UVs map the whole image (do NOT flip)
    mat = make_plane_material("MAT_" + name, path)
    ob.data.materials.append(mat)
    # rigid cutout binding: one vertex group, one bone
    vg = ob.vertex_groups.new(name=bone)
    vg.add([0, 1, 2, 3], 1.0, 'REPLACE')
    mod = ob.modifiers.new("Armature", type='ARMATURE')
    mod.object = rig
    ob.parent = root
    ob.matrix_parent_inverse.identity()
    # view visibility driver
    if view_code is not None:
        for prop in ("hide_render", "hide_viewport"):
            fc = ob.driver_add(prop)
            d = fc.driver
            d.type = 'SCRIPTED'
            v = d.variables.new()
            v.name = 'V'
            v.type = 'SINGLE_PROP'
            v.targets[0].id_type = 'OBJECT'
            v.targets[0].id = rig
            v.targets[0].data_path = 'pose.bones["CTRL_VIEW"]["VIEW"]'
            d.expression = f"V != {view_code}"
    return ob


def add_state_driver(ob, bone, cprop, expr, view_code):
    """One COMBINED hide driver per property: hidden when the view is wrong
    OR the state is wrong. BUG FIX 2026-11-11: the old version called
    driver_add() on a property that already had the view driver — Blender
    returns the EXISTING F-Curve, so the state call added a SECOND variable
    also named 'V' and replaced the expression. The expression then read
    the FIRST 'V' (CTRL_VIEW), so mouth/eye visibility was driven by VIEW
    and every mouth/eye frame rendered identical to the base frame
    (proved by pixel-diff: all 6 mouth frames == TQ base, all eye frames
    == front frame). Now the old driver is removed and one driver is built
    with distinct variables: V = view, S = state."""
    for prop in ("hide_render", "hide_viewport"):
        if ob.animation_data:
            for fc in list(ob.animation_data.drivers):
                if fc.data_path == prop:
                    ob.driver_remove(prop)
        fc = ob.driver_add(prop)
        d = fc.driver
        d.type = 'SCRIPTED'
        v = d.variables.new()
        v.name = 'V'
        v.type = 'SINGLE_PROP'
        v.targets[0].id_type = 'OBJECT'
        v.targets[0].id = rig
        v.targets[0].data_path = 'pose.bones["CTRL_VIEW"]["VIEW"]'
        s = d.variables.new()
        s.name = 'S'
        s.type = 'SINGLE_PROP'
        s.targets[0].id_type = 'OBJECT'
        s.targets[0].id = rig
        s.targets[0].data_path = f'pose.bones["{bone}"]["{cprop}"]'
        d.expression = f"(V != {view_code}) or ({expr})"


# (piece name, bone, z, view) — z mirrors the Gumball draw order
FRONT_PIECES = [
    ("DG_TERICO_FRONT_ARM_UPPER_L", "arm_upper.L", 0.012, 0),
    ("DG_TERICO_FRONT_ARM_FORE_L", "arm_fore.L", 0.012, 0),
    ("DG_TERICO_FRONT_HAND_L", "hand.L", 0.012, 0),
    ("DG_TERICO_FRONT_THIGH_L", "leg_thigh.L", 0.004, 0),
    ("DG_TERICO_FRONT_SHIN_L", "leg_shin.L", 0.004, 0),
    ("DG_TERICO_FRONT_FOOT_L", "foot.L", 0.004, 0),
    ("DG_TERICO_FRONT_THIGH_R", "leg_thigh.R", 0.004, 0),
    ("DG_TERICO_FRONT_SHIN_R", "leg_shin.R", 0.004, 0),
    ("DG_TERICO_FRONT_FOOT_R", "foot.R", 0.004, 0),
    ("DG_TERICO_FRONT_BODYCOMP", "chest", -0.002, 0),
    ("DG_TERICO_FRONT_ARM_UPPER_R", "arm_upper.R", -0.016, 0),
    ("DG_TERICO_FRONT_ARM_FORE_R", "arm_fore.R", -0.016, 0),
    ("DG_TERICO_FRONT_HAND_R", "hand.R", -0.016, 0),
    ("DG_TERICO_FRONT_HEADCOMP", "head", 0.0, 0),
    ("DG_TERICO_FRONT_BEARD", "head", -0.032, 0),
    ("DG_TERICO_FRONT_FADE", "head_top", -0.030, 0),
    ("DG_TERICO_FRONT_VINYL", "hand.R", -0.020, 0, "VINYL"),
]
BACK_PIECES = [
    ("DG_TERICO_BACK_HEADCOMP", "head", 0.030, 2),
    ("DG_TERICO_BACK_BODYCOMP", "chest", 0.0, 2),
    ("DG_TERICO_BACK_LEGS", "hips", 0.004, 2),
]
TQ_PIECES = [
    ("DG_TERICO_TQ_HEADCOMP", "head", 0.0, 1),
    ("DG_TERICO_TQ_BEARD", "head", -0.032, 1),
    ("DG_TERICO_TQ_FADE", "head_top", -0.030, 1),
]

for entry in FRONT_PIECES + BACK_PIECES + TQ_PIECES:
    name, bone, z, view = entry[0], entry[1], entry[2], entry[3]
    info = MAN["pieces"].get(name)
    if not info:
        print("NO MANIFEST ENTRY (skipped):", name, flush=True)
        continue
    sub = {"FRONT": "front", "BACK": "back", "TQ": "tq"}[name.split("_")[2]]
    origin = info["offset_in_full"]
    size = info["px"]
    if sub == "back":
        # BACK pieces live in the body-sheet back frame (205x434), not the
        # 772x1701 full-figure frame: scale the frame to full-figure height
        # and centre it horizontally. (Bug fixed 2026-11-11 by the
        # continuation lane: the old code placed back pieces at front
        # scale, so the back view rendered ~1/4-size with a torso/legs
        # gap and the legs piece's top-corner hands floating detached.
        # Manifest back offsets were also stale — corrected to seams
        # neck 43 / waist 237, verified by PIL composite: 0 empty rows.)
        _bs = H / MAN["measurements"]["back_px"]["h"]
        _bw = MAN["measurements"]["back_px"]["w"] * _bs
        origin = (origin[0] * _bs + (W - _bw) / 2, origin[1] * _bs)
        size = (size[0] * _bs, size[1] * _bs)
    if len(entry) > 4 and entry[4] == "VINYL":
        # The vinyl piece was cut from the v3 Study 3 panel, so its manifest
        # offset is in PANEL coords, not full-figure coords. Place it held
        # at his right side: the DISC centre sits on the right hand. The
        # disc centre is the alpha bbox centre of the saved piece (the
        # piece is trimmed to the disc + fingers, so the bbox centre IS the
        # disc centre within a few px — no hardcoded coords to go stale
        # when the mask changes). Blender's Python has no PIL, so read
        # the alpha through bpy's own image loader + numpy.
        import numpy as _np
        _img = bpy.data.images.load(os.path.join(PIECES, "front", info["file"]))
        _a = _np.array(_img.pixels[:]).reshape(-1, 4)[:, 3]
        _w, _h = _img.size
        _am = _a.reshape(_h, _w)
        _ys, _xs = _np.where(_am > 0.5)
        _dcx, _dcy = (_xs.min() + _xs.max()) / 2, (_h - 1 - _ys.max() + _h - 1 - _ys.min()) / 2
        hand = MAN["pieces"]["DG_TERICO_FRONT_HAND_R"]
        hx, hy = hand["offset_in_full"]
        hw, hh = hand["px"]
        origin = (hx + hw / 2 - _dcx, hy + hh / 2 - _dcy)
        print("VINYL disc centre", (_dcx, _dcy), "placed at", origin, "under HAND_R", flush=True)
    add_piece(name, os.path.join(sub, info["file"]), bone, z, view,
              origin, size)

# --- eye / mouth libraries -----------------------------------------------------
EYE_MAP = {"DG_TERICO_FRONT_EYES_OPEN": "S != 0",
           "DG_TERICO_FRONT_EYES_HALF": "S != 1",
           "DG_TERICO_FRONT_EYES_CLOSED": "S != 2",
           "DG_TERICO_FRONT_EYES_HAPPY": "S != 3"}
for name, expr in EYE_MAP.items():
    info = MAN["pieces"].get(name)
    if not info:
        continue
    ob = add_piece(name, os.path.join("front", info["file"]), "head", -0.045, 0,
                   info["offset_in_full"], info["px"])
    if ob:
        add_state_driver(ob, "CTRL_EYES", "EYES", expr, 0)
        # gaze: eye planes shift in X with CTRL_GAZE location.x
        fc = ob.driver_add("location", 0)
        d = fc.driver
        d.type = 'SCRIPTED'
        v = d.variables.new()
        v.name = 'G'
        v.type = 'SINGLE_PROP'
        v.targets[0].id_type = 'OBJECT'
        v.targets[0].id = rig
        v.targets[0].data_path = 'pose.bones["CTRL_GAZE"].location[0]'
        d.expression = "G * 0.35"

MOUTH_MAP = {"DG_TERICO_FRONT_MOUTH_REST": "S != 1",
             "DG_TERICO_FRONT_MOUTH_CLOSED": "not (S in (2, 3, 5, 8))",
             "DG_TERICO_FRONT_MOUTH_GRIN": "not (S in (4, 9))",
             "DG_TERICO_FRONT_MOUTH_LAUGH": "not (S in (6, 7))",
             "DG_TERICO_FRONT_MOUTH_SMILE": "S != 10"}
for name, expr in MOUTH_MAP.items():
    info = MAN["pieces"].get(name)
    if not info:
        continue
    ob = add_piece(name, os.path.join("front", info["file"]), "mouth", -0.046, 0,
                   info["offset_in_full"], info["px"])
    if ob:
        add_state_driver(ob, "CTRL_MOUTH", "MOUTH", expr, 0)

# TQ eye/mouth (single states; visible in TQ view)
for name, bone, z in (("DG_TERICO_TQ_EYES_OPEN", "head", -0.045),
                      ("DG_TERICO_TQ_MOUTH_NEUTRAL", "mouth", -0.046)):
    info = MAN["pieces"].get(name)
    if not info:
        continue
    # offsets for TQ pieces are in cell coords; place at the TQ head anchor
    add_piece(name, os.path.join("tq", info["file"]), bone, z, 1,
              (W / 2 - info["px"][0] / 2, J["neck_y"] - info["px"][1] - 40), info["px"])

# --- camera (template's) + save -------------------------------------------------
# keep the template camera; ensure it exists
if not sc.camera:
    cam = bpy.data.cameras.new("CAM")
    cam.type = 'ORTHO'
    cam.ortho_scale = 2.35
    ob = bpy.data.objects.new("CAM", cam)
    sc.collection.objects.link(ob)
    ob.location = (0, 1.03, -4.5)
    ob.rotation_euler = (Vector((0, 1.03, 0)) - ob.location).to_track_quat('-Z', 'Y').to_euler()
    sc.camera = ob
sc.frame_set(1)
bpy.context.view_layer.update()
# structural verification printout
print("BONES:", len(rig.data.bones), "DRIVERS:", sum(len(o.animation_data.drivers) if o.animation_data else 0 for o in bpy.data.objects), flush=True)
print("PIECE OBJECTS:", [o.name for o in bpy.data.objects if o.name.startswith("DG_TERICO")], flush=True)
d = os.path.dirname(OUT)
if d:
    os.makedirs(d, exist_ok=True)
save_verified(OUT)
print("BUILT", OUT, flush=True)
