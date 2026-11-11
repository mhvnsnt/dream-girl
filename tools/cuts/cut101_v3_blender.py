#!/usr/bin/env python3
"""CUT 101 v3 — 3D-toon Quezada with real motion, official sheet as identity.

Method: a poseable 3D toon body (cel + inverted-hull line) is keyed through a
real performance (wake, turn to the mirror, arm rising on an arc, weight
shift, dread/shirt follow-through, notice). Each unique exposure is a new
pose rendered as a new drawing — not a transform of one raster.

Identity: official head studies (front + profile) as face cards, shirt graphic,
pointing hand, and resolved Stand art from the owner's design sheet. No AI
faces. Skin / wardrobe colors sampled from the sheet.

Invoked as `python3 tools/cuts/build_cut.py cut101-v3`.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import bpy
from mathutils import Euler, Vector

# ---------------------------------------------------------------------------
# Paths
# ---------------------------------------------------------------------------

def _argv():
    argv = sys.argv[sys.argv.index("--") + 1 :] if "--" in sys.argv else []
    out = {"repo": "/workspace/dream-girl-p4", "out": "", "test_poses": False}
    i = 0
    while i < len(argv):
        if argv[i] == "--repo" and i + 1 < len(argv):
            out["repo"] = argv[i + 1]; i += 2
        elif argv[i] == "--out" and i + 1 < len(argv):
            out["out"] = argv[i + 1]; i += 2
        elif argv[i] == "--test-poses":
            out["test_poses"] = True; i += 1
        else:
            i += 1
    return out

A = _argv()
REPO = Path(A["repo"])
OUT = Path(A["out"]) if A["out"] else REPO / "episodes/ep01/cut101-quezada-morning/cut101-v3"
TEX = OUT / "textures"
PLATES = REPO / "production/backgrounds/ep01/quezada-room-morning"
BLEND = OUT / "cut101_v3.blend"
FPS = 24
FRAME_END = 480

# Skin: high-key sheet fill (anime paper-white) + cooler cel shadow.
SKIN = (0.95, 0.925, 0.90, 1)
SKIN_SH = (0.72, 0.64, 0.62, 1)
TEE = (0.04, 0.04, 0.045, 1)
PANTS = (0.06, 0.055, 0.05, 1)
BOOT = (0.09, 0.085, 0.08, 1)
STRAP = (0.02, 0.02, 0.02, 1)
DREAD = (0.07, 0.05, 0.04, 1)
DREAD_TIP = (0.45, 0.42, 0.38, 1)
LINE = (0.02, 0.02, 0.03, 1)
STAND_COL = (0.35, 0.65, 1.0, 1)
STAND_CORE = (0.15, 0.35, 0.85, 1)


def ensure_engine(scene):
    for name in ("BLENDER_EEVEE", "BLENDER_EEVEE_NEXT"):
        try:
            scene.render.engine = name
            return name
        except Exception:
            continue
    scene.render.engine = "BLENDER_EEVEE"
    return scene.render.engine



def iter_fcurves(id_data):
    """Blender 5.2 layered actions: fcurves live on the channelbag, not Action."""
    ad = getattr(id_data, "animation_data", None)
    if not ad or not ad.action:
        return
    act = ad.action
    if hasattr(act, "fcurves") and act.fcurves:
        yield from act.fcurves
        return
    try:
        for layer in act.layers:
            for strip in layer.strips:
                bags = strip.channelbags if hasattr(strip, "channelbags") else []
                for bag in bags:
                    if hasattr(bag, "fcurves"):
                        yield from bag.fcurves
    except Exception as e:
        print("iter_fcurves:", type(e).__name__, e)


def key(obj, data_path, frame, value, interp="BEZIER", index=-1):
    if data_path == "rotation_euler":
        obj.rotation_euler = value
    elif data_path == "location":
        obj.location = value
    elif data_path == "scale":
        obj.scale = value
    obj.keyframe_insert(data_path, frame=frame, index=index)
    for fc in iter_fcurves(obj):
        if fc.data_path != data_path:
            continue
        for kp in fc.keyframe_points:
            if int(kp.co[0]) == frame:
                kp.interpolation = interp


def key_pose(pb, frame, euler, interp="BEZIER"):
    pb.rotation_mode = "XYZ"
    pb.rotation_euler = Euler(euler)
    pb.keyframe_insert("rotation_euler", frame=frame)
    for fc in iter_fcurves(pb.id_data):
        if fc.data_path.endswith("rotation_euler") and f'"{pb.name}"' in fc.data_path:
            for kp in fc.keyframe_points:
                if int(kp.co[0]) == frame:
                    kp.interpolation = interp


# ---------------------------------------------------------------------------
# Materials
# ---------------------------------------------------------------------------

def _new_mat(name):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    return mat, nt


def toon_mat(name, color, shadow=None, emission=1.0, roughness=1.0):
    """Cel-look emission (readable even without a light). A facing ramp splits
    highlight / shadow so it does not read as unlit clay."""
    mat, nt = _new_mat(name)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    lw = nt.nodes.new("ShaderNodeLayerWeight")
    lw.inputs["Blend"].default_value = 0.5
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    sh = shadow or (color[0] * 0.65, color[1] * 0.62, color[2] * 0.6, 1)
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = sh
    ramp.color_ramp.elements[1].position = 0.35
    ramp.color_ramp.elements[1].color = color
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = emission
    nt.links.new(lw.outputs["Facing"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"])
    nt.links.new(em.outputs["Emission"], outn.inputs["Surface"])
    return mat


def emission_mat(name, color, strength=2.5):
    mat, nt = _new_mat(name)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = color
    em.inputs["Strength"].default_value = strength
    # a little translucency via add of transparent
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    add = nt.nodes.new("ShaderNodeAddShader")
    nt.links.new(em.outputs["Emission"], add.inputs[0])
    nt.links.new(trans.outputs["BSDF"], add.inputs[1])
    nt.links.new(add.outputs["Shader"], outn.inputs["Surface"])
    mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    return mat


def image_mat(name, path, emission=0.35, alpha=True, interpolation="Linear"):
    mat, nt = _new_mat(name)
    img = bpy.data.images.load(str(path), check_existing=True)
    img.alpha_mode = "STRAIGHT"
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = interpolation
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Strength"].default_value = emission
    nt.links.new(tex.outputs["Color"], em.inputs["Color"])
    if alpha:
        trans = nt.nodes.new("ShaderNodeBsdfTransparent")
        mix = nt.nodes.new("ShaderNodeMixShader")
        nt.links.new(tex.outputs["Alpha"], mix.inputs["Fac"])
        nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
        nt.links.new(em.outputs["Emission"], mix.inputs[2])
        nt.links.new(mix.outputs["Shader"], outn.inputs["Surface"])
        mat.blend_method = "BLEND"
        if hasattr(mat, "surface_render_method"):
            mat.surface_render_method = "BLENDED"
        if hasattr(mat, "use_backface_culling"):
            mat.use_backface_culling = True
    else:
        nt.links.new(em.outputs["Emission"], outn.inputs["Surface"])
    return mat, img


def outline_mat():
    name = "OUTLINE_INK"
    if name in bpy.data.materials:
        return bpy.data.materials[name]
    mat, nt = _new_mat(name)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = LINE
    em.inputs["Strength"].default_value = 1.0
    nt.links.new(em.outputs["Emission"], outn.inputs["Surface"])
    if hasattr(mat, "use_backface_culling"):
        mat.use_backface_culling = True
    if hasattr(mat, "use_backface_culling_shadow"):
        mat.use_backface_culling_shadow = True
    # inverted hull shows only backfaces: flip cull if the API supports invert
    # Solidify with flip normals + this mat: we want those flipped faces visible.
    # Disable culling so the extruded backfaces render as ink.
    if hasattr(mat, "use_backface_culling"):
        mat.use_backface_culling = False
    return mat


def add_outline(obj, thickness=0.008):
    # Disabled: the solidify hull rendered as a black shell over the body
    # in EEVEE (backfaces of the shell covered the toon surfaces). Line art
    # can come back as a material-offset hull once the body reads clearly.
    return None
    if obj.type != "MESH":
        return
    if not obj.data.materials:
        return
    ink = outline_mat()
    if ink.name not in [m.name for m in obj.data.materials if m]:
        obj.data.materials.append(ink)
    # material index of ink
    idx = list(obj.data.materials).index(ink)
    solid = obj.modifiers.new("Outline", "SOLIDIFY")
    solid.thickness = thickness
    solid.offset = 1.0
    solid.use_flip_normals = True
    solid.use_rim = False
    solid.material_offset = idx
    if hasattr(solid, "nonmanifold_offset_mode"):
        pass
    return solid


# ---------------------------------------------------------------------------
# Mesh primitives
# ---------------------------------------------------------------------------

def _link(obj, col):
    col.objects.link(obj)
    if obj.name in bpy.context.scene.collection.objects and col != bpy.context.scene.collection:
        try:
            bpy.context.scene.collection.objects.unlink(obj)
        except Exception:
            pass
    return obj


def mesh_obj(name, verts, faces, col, mat=None, smooth=True):
    me = bpy.data.meshes.new(name + "_ME")
    me.from_pydata(verts, [], faces)
    me.update()
    obj = bpy.data.objects.new(name, me)
    if smooth:
        for p in me.polygons:
            p.use_smooth = True
    if mat:
        obj.data.materials.append(mat)
    return _link(obj, col)


def add_cylinder(name, radius, depth, loc, col, mat, rot=(0, 0, 0), verts=16, scale=None):
    bpy.ops.mesh.primitive_cylinder_add(vertices=verts, radius=radius, depth=depth,
                                        location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if scale:
        obj.scale = scale
        bpy.ops.object.transform_apply(scale=True)
    if mat:
        obj.data.materials.clear()
        obj.data.materials.append(mat)
    for p in obj.data.polygons:
        p.use_smooth = True
    return _link(obj, col)


def add_sphere(name, radius, loc, col, mat, segments=12):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=segments, ring_count=max(6, segments // 2),
                                         radius=radius, location=loc)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.clear()
        obj.data.materials.append(mat)
    for p in obj.data.polygons:
        p.use_smooth = True
    return _link(obj, col)


def add_cube(name, size, loc, col, mat, scale=None, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_cube_add(size=1, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if isinstance(size, (int, float)):
        obj.scale = (size, size, size)
    else:
        obj.scale = size
    if scale:
        obj.scale = tuple(a * b for a, b in zip(obj.scale, scale))
    bpy.ops.object.transform_apply(scale=True, rotation=True)
    if mat:
        obj.data.materials.clear()
        obj.data.materials.append(mat)
    return _link(obj, col)


def add_plane(name, size, loc, col, mat, rot=(0, 0, 0)):
    bpy.ops.mesh.primitive_plane_add(size=size, location=loc, rotation=rot)
    obj = bpy.context.active_object
    obj.name = name
    if mat:
        obj.data.materials.clear()
        obj.data.materials.append(mat)
    return _link(obj, col)


def bind(obj, arm_obj, bone_name):
    """Rigid bind to one bone, preserving the object's current world matrix."""
    mw = obj.matrix_world.copy()
    obj.parent = arm_obj
    obj.parent_type = "BONE"
    obj.parent_bone = bone_name
    obj.matrix_world = mw
    return obj


# ---------------------------------------------------------------------------
# Armature
# ---------------------------------------------------------------------------

# Rest-pose joint positions (meters). Feet at z=0. Height to dread tip ~1.82.
J = {
    "root":   (0.00, 0.00, 0.00),
    "hip":    (0.00, 0.00, 0.96),
    "spine":  (0.00, 0.00, 1.12),
    "chest":  (0.00, 0.00, 1.32),
    "neck":   (0.00, 0.00, 1.48),
    "head":   (0.00, 0.00, 1.55),
    "head_t": (0.00, 0.00, 1.78),
    "sh_L":   (0.20, 0.00, 1.44),  # character's left / viewer's right (hanging)
    "sh_R":   (-0.20, 0.00, 1.44), # character's right / pointing
    "el_L":   (0.28, 0.02, 1.16),
    "wr_L":   (0.30, 0.04, 0.92),
    "hd_L":   (0.30, 0.04, 0.82),
    "el_R":   (-0.28, 0.02, 1.16),
    "wr_R":   (-0.30, 0.04, 0.92),
    "hd_R":   (-0.30, 0.04, 0.82),
    "th_L":   (0.10, 0.00, 0.96),
    "kn_L":   (0.12, 0.02, 0.54),
    "an_L":   (0.12, 0.04, 0.14),
    "ft_L":   (0.12, 0.10, 0.04),
    "th_R":   (-0.10, 0.00, 0.96),
    "kn_R":   (-0.12, 0.02, 0.54),
    "an_R":   (-0.12, 0.04, 0.14),
    "ft_R":   (-0.12, 0.10, 0.04),
}


def build_armature(name, col):
    arm = bpy.data.armatures.new(name + "_ARM")
    obj = bpy.data.objects.new(name, arm)
    col.objects.link(obj)
    bpy.context.view_layer.objects.active = obj
    obj.select_set(True)
    bpy.ops.object.mode_set(mode="EDIT")
    eb = arm.edit_bones

    def b(n, head, tail, parent=None, connect=False):
        bone = eb.new(n)
        bone.head = Vector(head)
        bone.tail = Vector(tail)
        bone.use_deform = True
        if parent:
            bone.parent = eb[parent]
            bone.use_connect = connect
        return bone

    b("root", (0, -0.08, 0), (0, 0.08, 0))
    b("hip", J["hip"], J["spine"], "root")
    b("spine", J["spine"], J["chest"], "hip", True)
    b("chest", J["chest"], J["neck"], "spine", True)
    b("neck", J["neck"], J["head"], "chest", True)
    b("head", J["head"], J["head_t"], "neck", True)
    # arms — rest is a relaxed A-pose (already in J)
    b("shoulder_L", (0.08, 0, 1.44), J["sh_L"], "chest")
    b("upper_arm_L", J["sh_L"], J["el_L"], "shoulder_L", True)
    b("forearm_L", J["el_L"], J["wr_L"], "upper_arm_L", True)
    b("hand_L", J["wr_L"], J["hd_L"], "forearm_L", True)
    b("shoulder_R", (-0.08, 0, 1.44), J["sh_R"], "chest")
    b("upper_arm_R", J["sh_R"], J["el_R"], "shoulder_R", True)
    b("forearm_R", J["el_R"], J["wr_R"], "upper_arm_R", True)
    b("hand_R", J["wr_R"], J["hd_R"], "forearm_R", True)
    # a simple index finger for the point (along -Z-up from hand in rest; we'll pose it)
    b("index_R", J["hd_R"], (J["hd_R"][0], J["hd_R"][1], J["hd_R"][2] - 0.09), "hand_R", True)
    # legs
    b("thigh_L", J["th_L"], J["kn_L"], "hip")
    b("shin_L", J["kn_L"], J["an_L"], "thigh_L", True)
    b("foot_L", J["an_L"], J["ft_L"], "shin_L", True)
    b("thigh_R", J["th_R"], J["kn_R"], "hip")
    b("shin_R", J["kn_R"], J["an_R"], "thigh_R", True)
    b("foot_R", J["an_R"], J["ft_R"], "shin_R", True)
    # follow-through
    b("shirt_hem", (0, 0.04, 1.18), (0, 0.10, 1.05), "spine")
    b("dread_F", (0, -0.06, 1.70), (0, -0.10, 1.42), "head")
    b("dread_L", (0.12, 0.00, 1.70), (0.18, 0.02, 1.40), "head")
    b("dread_R", (-0.12, 0.00, 1.70), (-0.18, 0.02, 1.40), "head")
    b("dread_B", (0, 0.08, 1.70), (0, 0.14, 1.42), "head")

    bpy.ops.object.mode_set(mode="POSE")
    for pb in obj.pose.bones:
        pb.rotation_mode = "XYZ"
    bpy.ops.object.mode_set(mode="OBJECT")
    obj.show_in_front = True
    return obj


# ---------------------------------------------------------------------------
# Character meshes
# ---------------------------------------------------------------------------

def build_body(prefix, arm, col, mats, outline_thick=0.007):
    """Segmented toon body, each piece bound to one bone."""
    m_skin, m_tee, m_pants, m_boot, m_strap, m_dread = (
        mats["skin"], mats["tee"], mats["pants"], mats["boot"], mats["strap"], mats["dread"]
    )
    parts = []

    def P(obj, bone, outline=True):
        bind(obj, arm, bone)
        if outline:
            add_outline(obj, outline_thick)
        parts.append(obj)
        return obj

    # torso / tee (loose)
    P(add_cylinder(f"{prefix}_torso", 0.16, 0.36, (0, 0.02, 1.30), col, m_tee, verts=16,
                   scale=(1.15, 0.85, 1.0)), "chest")
    # extra volume for oversized tee hem
    P(add_cylinder(f"{prefix}_tee_hem", 0.18, 0.16, (0, 0.03, 1.12), col, m_tee, verts=16,
                   scale=(1.25, 0.90, 1.0)), "shirt_hem")
    # neck
    P(add_cylinder(f"{prefix}_neck", 0.05, 0.08, (0, 0.0, 1.50), col, m_skin, verts=12), "neck")
    # head volume (sits behind the official face card)
    P(add_sphere(f"{prefix}_cranium", 0.11, (0, 0.01, 1.64), col, m_skin, segments=16), "head", outline=True)

    # shoulders
    P(add_sphere(f"{prefix}_sh_L", 0.07, J["sh_L"], col, m_tee, segments=12), "shoulder_L")
    P(add_sphere(f"{prefix}_sh_R", 0.07, J["sh_R"], col, m_tee, segments=12), "shoulder_R")
    # upper arms (tee sleeves mid-bicep + skin)
    mid_uL = ((J["sh_L"][0] + J["el_L"][0]) / 2, (J["sh_L"][1] + J["el_L"][1]) / 2,
              (J["sh_L"][2] + J["el_L"][2]) / 2)
    mid_uR = ((J["sh_R"][0] + J["el_R"][0]) / 2, (J["sh_R"][1] + J["el_R"][1]) / 2,
              (J["sh_R"][2] + J["el_R"][2]) / 2)
    # sleeve (upper third) + skin forearm path
    P(add_cylinder(f"{prefix}_sleeve_L", 0.055, 0.16, (J["sh_L"][0] + 0.02, 0.01, J["sh_L"][2] - 0.07),
                   col, m_tee, rot=(0.3, 0, 0.25), verts=12), "upper_arm_L")
    P(add_cylinder(f"{prefix}_sleeve_R", 0.055, 0.16, (J["sh_R"][0] - 0.02, 0.01, J["sh_R"][2] - 0.07),
                   col, m_tee, rot=(0.3, 0, -0.25), verts=12), "upper_arm_R")
    P(add_cylinder(f"{prefix}_uarm_L", 0.042, 0.22, mid_uL, col, m_skin, rot=(0.35, 0, 0.25), verts=12),
      "upper_arm_L")
    P(add_cylinder(f"{prefix}_uarm_R", 0.042, 0.22, mid_uR, col, m_skin, rot=(0.35, 0, -0.25), verts=12),
      "upper_arm_R")
    mid_fL = ((J["el_L"][0] + J["wr_L"][0]) / 2, (J["el_L"][1] + J["wr_L"][1]) / 2,
              (J["el_L"][2] + J["wr_L"][2]) / 2)
    mid_fR = ((J["el_R"][0] + J["wr_R"][0]) / 2, (J["el_R"][1] + J["wr_R"][1]) / 2,
              (J["el_R"][2] + J["wr_R"][2]) / 2)
    P(add_sphere(f"{prefix}_el_L", 0.04, J["el_L"], col, m_skin, segments=10), "forearm_L")
    P(add_sphere(f"{prefix}_el_R", 0.04, J["el_R"], col, m_skin, segments=10), "forearm_R")
    P(add_cylinder(f"{prefix}_farm_L", 0.035, 0.24, mid_fL, col, m_skin, rot=(0.2, 0, 0.08), verts=12),
      "forearm_L")
    P(add_cylinder(f"{prefix}_farm_R", 0.035, 0.24, mid_fR, col, m_skin, rot=(0.2, 0, -0.08), verts=12),
      "forearm_R")
    # hands
    P(add_sphere(f"{prefix}_hand_L", 0.045, J["wr_L"], col, m_skin, segments=10), "hand_L")
    P(add_sphere(f"{prefix}_hand_R", 0.045, J["wr_R"], col, m_skin, segments=10), "hand_R")
    # pointing finger (rest: down; posed up in the point)
    P(add_cylinder(f"{prefix}_index_R", 0.012, 0.09, (J["hd_R"][0], J["hd_R"][1], J["hd_R"][2] - 0.04),
                   col, m_skin, verts=8), "index_R")

    # hips / pants
    P(add_cylinder(f"{prefix}_hips", 0.15, 0.18, (0, 0.02, 0.96), col, m_pants, verts=14,
                   scale=(1.15, 0.85, 1.0)), "hip")
    mid_tL = ((J["th_L"][0] + J["kn_L"][0]) / 2, 0.02, (J["th_L"][2] + J["kn_L"][2]) / 2)
    mid_tR = ((J["th_R"][0] + J["kn_R"][0]) / 2, 0.02, (J["th_R"][2] + J["kn_R"][2]) / 2)
    P(add_cylinder(f"{prefix}_thigh_L", 0.085, 0.40, mid_tL, col, m_pants, verts=12, scale=(1.1, 0.9, 1)),
      "thigh_L")
    P(add_cylinder(f"{prefix}_thigh_R", 0.085, 0.40, mid_tR, col, m_pants, verts=12, scale=(1.1, 0.9, 1)),
      "thigh_R")
    mid_sL = ((J["kn_L"][0] + J["an_L"][0]) / 2, 0.03, (J["kn_L"][2] + J["an_L"][2]) / 2)
    mid_sR = ((J["kn_R"][0] + J["an_R"][0]) / 2, 0.03, (J["kn_R"][2] + J["an_R"][2]) / 2)
    P(add_cylinder(f"{prefix}_shin_L", 0.065, 0.38, mid_sL, col, m_pants, verts=12, scale=(1.1, 0.9, 1)),
      "shin_L")
    P(add_cylinder(f"{prefix}_shin_R", 0.065, 0.38, mid_sR, col, m_pants, verts=12, scale=(1.1, 0.9, 1)),
      "shin_R")
    # straps (horizontal bands on thighs + shins)
    for i, (z, bone, x) in enumerate((
        (0.82, "thigh_L", 0.11), (0.70, "thigh_L", 0.11),
        (0.82, "thigh_R", -0.11), (0.70, "thigh_R", -0.11),
        (0.42, "shin_L", 0.12), (0.30, "shin_L", 0.12),
        (0.42, "shin_R", -0.12), (0.30, "shin_R", -0.12),
    )):
        P(add_cylinder(f"{prefix}_strap_{i}", 0.09, 0.025, (x, 0.03, z), col, m_strap, verts=10,
                       scale=(1.05, 0.85, 1)), bone, outline=False)

    # platform boots — chunky, iconic
    for side, bone, x in (("L", "foot_L", 0.12), ("R", "foot_R", -0.12)):
        P(add_cube(f"{prefix}_boot_{side}", (0.16, 0.28, 0.16), (x, 0.08, 0.14), col, m_boot), bone)
        P(add_cube(f"{prefix}_platform_{side}", (0.17, 0.30, 0.08), (x, 0.09, 0.04), col, m_boot), bone)
        P(add_cube(f"{prefix}_sole_{side}", (0.18, 0.32, 0.03), (x, 0.09, 0.015), col, m_strap), bone, outline=False)

    # 3D dreads — back and sides only (front likeness is the official face card)
    import random
    rng = random.Random(101)
    for i in range(14):
        ang = math.radians(-40 + i * 12)  # around the back half
        # skip a front 80-degree window so we don't cover the face card
        if -0.55 < ang < 0.55:
            continue
        r = 0.09
        hx = r * math.sin(ang)
        hy = r * math.cos(ang)
        length = 0.28 + rng.random() * 0.10
        bone = "dread_B"
        if ang < -0.8:
            bone = "dread_R"
        elif ang > 0.8:
            bone = "dread_L"
        root = (hx, hy + 0.02, 1.72)
        mid = (hx * 1.4, hy * 1.5, 1.72 - length * 0.55)
        # two-segment tube
        P(add_cylinder(f"{prefix}_dread_{i}a", 0.015 + rng.random() * 0.006, length * 0.55,
                       ((root[0] + mid[0]) / 2, (root[1] + mid[1]) / 2, (root[2] + mid[2]) / 2),
                       col, m_dread, rot=(0.5 + 0.2 * hy, 0, ang), verts=6), bone, outline=False)
        tipc = m_dread if rng.random() > 0.4 else mats.get("dread_tip", m_dread)
        end = (mid[0] * 1.1, mid[1] * 1.2, 1.72 - length)
        P(add_cylinder(f"{prefix}_dread_{i}b", 0.012, length * 0.5,
                       ((mid[0] + end[0]) / 2, (mid[1] + end[1]) / 2, (mid[2] + end[2]) / 2),
                       col, tipc, rot=(0.7, 0, ang), verts=6), bone, outline=False)
    return parts


def add_face_cards(prefix, arm, col, tex):
    """Official front + profile head studies as 2.5D cards on the head bone."""
    front_mat, _ = image_mat(f"{prefix}_FACE_F", tex / "face_front.png", emission=0.55)
    prof_mat, _ = image_mat(f"{prefix}_FACE_P", tex / "face_profile.png", emission=0.55)
    # Front card faces +Y (toward camera, which looks from -Y).
    # Head is at z=1.55–1.78; card centered ~1.62, height ~0.42 (dreads included).
    front = add_plane(f"{prefix}_face_front", 0.42, (0.0, -0.11, 1.64), col, front_mat,
                      rot=(math.radians(90), 0, 0))
    # slightly taller than wide
    front.scale = (1.05, 1.15, 1)
    bpy.context.view_layer.objects.active = front
    front.select_set(True)
    bpy.ops.object.transform_apply(scale=True)
    bind(front, arm, "head")

    # Profile (left side of the head = +X, character's left). The study is "left side".
    # Plane faces +X so we see it when the head yaws toward the camera's right / his left.
    prof = add_plane(f"{prefix}_face_profile", 0.42, (0.11, 0.00, 1.64), col, prof_mat,
                     rot=(math.radians(90), 0, math.radians(90)))
    prof.scale = (1.0, 1.10, 1)
    bpy.context.view_layer.objects.active = prof
    prof.select_set(True)
    bpy.ops.object.transform_apply(scale=True)
    bind(prof, arm, "head")
    return front, prof


def add_shirt_graphic(prefix, arm, col, tex):
    mat, _ = image_mat(f"{prefix}_GRAPHIC", tex / "shirt_graphic.png", emission=0.4)
    # chest decal, slightly in front of the tee
    pl = add_plane(f"{prefix}_graphic", 0.28, (0.0, -0.16, 1.30), col, mat,
                   rot=(math.radians(90), 0, 0))
    pl.scale = (0.85, 1.05, 1)
    bpy.context.view_layer.objects.active = pl
    pl.select_set(True)
    bpy.ops.object.transform_apply(scale=True)
    bind(pl, arm, "chest")
    return pl


def add_point_hand_card(prefix, arm, col, tex):
    """Official pointing hand — visible when the arm reaches the point pose."""
    mat, _ = image_mat(f"{prefix}_HAND", tex / "point_hand.png", emission=0.5)
    # sits at the right hand; will be scaled in during the point
    pl = add_plane(f"{prefix}_point_hand", 0.16, (J["hd_R"][0], J["hd_R"][1] - 0.04, J["hd_R"][2]),
                   col, mat, rot=(math.radians(90), 0, 0))
    bind(pl, arm, "hand_R")
    # hidden in rest (scale 0); animation turns it on
    pl.scale = (0, 0, 0)
    return pl


def make_quezada_mats():
    return {
        "skin": toon_mat("Q_SKIN", SKIN, SKIN_SH, emission=1.0),
        "tee": toon_mat("Q_TEE", TEE, (0.02, 0.02, 0.025, 1), emission=1.0),
        "pants": toon_mat("Q_PANTS", PANTS, (0.03, 0.028, 0.025, 1), emission=1.0),
        "boot": toon_mat("Q_BOOT", BOOT, (0.015, 0.015, 0.015, 1), emission=1.0),
        "strap": toon_mat("Q_STRAP", STRAP, (0.01, 0.01, 0.01, 1), emission=1.0),
        "dread": toon_mat("Q_DREAD", DREAD, (0.03, 0.02, 0.015, 1), emission=1.0),
        "dread_tip": toon_mat("Q_DREAD_TIP", DREAD_TIP, (0.22, 0.20, 0.18, 1), emission=1.0),
    }


def make_stand_mats():
    return {
        "skin": emission_mat("S_BODY", (0.45, 0.75, 1.0, 1), 0.9),
        "tee": emission_mat("S_CLOAK", (0.30, 0.55, 1.0, 1), 0.7),
        "pants": emission_mat("S_LEG", (0.25, 0.50, 0.95, 1), 0.7),
        "boot": emission_mat("S_FOOT", (0.40, 0.70, 1.0, 1), 0.8),
        "strap": emission_mat("S_STRAP", (0.55, 0.85, 1.0, 1), 1.4),
        "dread": emission_mat("S_FLAME", (0.70, 0.90, 1.0, 1), 1.2),
        "dread_tip": emission_mat("S_FLAME_TIP", (0.9, 0.95, 1.0, 1), 1.5),
    }


# ---------------------------------------------------------------------------
# Room, camera, lights, comp
# ---------------------------------------------------------------------------

def plate(name, path, depth, collection, width, z_center, emission=0.05):
    img = bpy.data.images.load(str(path), check_existing=True)
    w, h = img.size
    aspect = w / float(h)
    height = width / aspect
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0.0, depth, z_center))
    obj = bpy.context.active_object
    obj.name = name
    obj.rotation_euler = (math.pi / 2, 0, 0)
    obj.scale = (width, height, 1)
    bpy.ops.object.transform_apply(location=False, rotation=True, scale=True)
    obj.location = (0.0, depth, z_center)
    mat = bpy.data.materials.new(name=f"{name}_MAT")
    mat.use_nodes = True
    nt = mat.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    bsdf = nt.nodes.new("ShaderNodeBsdfPrincipled")
    tex = nt.nodes.new("ShaderNodeTexImage")
    tex.image = img
    tex.interpolation = "Linear"
    nt.links.new(tex.outputs["Color"], bsdf.inputs["Base Color"])
    if "Alpha" in tex.outputs and "Alpha" in bsdf.inputs:
        nt.links.new(tex.outputs["Alpha"], bsdf.inputs["Alpha"])
    if "Roughness" in bsdf.inputs:
        bsdf.inputs["Roughness"].default_value = 1.0
    if "Specular IOR Level" in bsdf.inputs:
        bsdf.inputs["Specular IOR Level"].default_value = 0.0
    if "Emission Color" in bsdf.inputs:
        nt.links.new(tex.outputs["Color"], bsdf.inputs["Emission Color"])
        bsdf.inputs["Emission Strength"].default_value = emission
    nt.links.new(bsdf.outputs["BSDF"], outn.inputs["Surface"])
    mat.blend_method = "BLEND"
    if hasattr(mat, "surface_render_method"):
        mat.surface_render_method = "BLENDED"
    obj.data.materials.append(mat)
    collection.objects.link(obj)
    if obj.name in bpy.context.scene.collection.objects:
        bpy.context.scene.collection.objects.unlink(obj)
    return obj


def empty(name, loc, collection):
    e = bpy.data.objects.new(name, None)
    e.empty_display_type = "PLAIN_AXES"
    e.location = loc
    collection.objects.link(e)
    return e


def add_lights(col):
    # Warm morning window from the left (matches the BG shaft)
    def lamp(name, typ, loc, energy, color, size=0.4):
        d = bpy.data.lights.new(name, typ)
        d.energy = energy
        d.color = color
        if typ == "AREA" and hasattr(d, "size"):
            d.size = size
        o = bpy.data.objects.new(name, d)
        o.location = loc
        col.objects.link(o)
        return o
    sun = lamp("L_WINDOW", "AREA", (-2.2, -0.4, 2.2), 80.0, (1.0, 0.92, 0.78), 1.6)
    sun.rotation_euler = (math.radians(55), 0, math.radians(-35))
    lamp("L_FILL", "AREA", (1.4, -2.2, 1.7), 25.0, (0.75, 0.82, 1.0), 1.2)
    lamp("L_RIM", "AREA", (0.2, 1.8, 2.0), 18.0, (1.0, 0.95, 0.9), 0.8)
    lamp("L_BOUNCE", "AREA", (0.0, -1.0, 0.2), 8.0, (0.6, 0.55, 0.5), 2.0)


def add_compositor(scene):
    try:
        ng = bpy.data.node_groups.new("CUT101V3_COMP", "CompositorNodeTree")
        scene.compositing_node_group = ng
        rl = ng.nodes.new("CompositorNodeRLayers")
        rl.location = (0, 0)
        glare = ng.nodes.new("CompositorNodeGlare")
        glare.location = (240, 80)
        try:
            glare.glare_type = "BLOOM"
        except Exception:
            try:
                glare.glare_type = "FOG_GLOW"
            except Exception:
                pass
        blur = ng.nodes.new("CompositorNodeBlur")
        blur.location = (240, -200)
        try:
            blur.inputs["Size"].default_value = (1.0, 1.0)
        except Exception:
            pass
        mixb = ng.nodes.new("ShaderNodeMixRGB")
        mixb.blend_type = "MIX"
        mixb.inputs[0].default_value = 0.07
        mixb.location = (500, 0)
        noise = ng.nodes.new("ShaderNodeTexWhiteNoise")
        noise.location = (500, -240)
        mixg = ng.nodes.new("ShaderNodeMixRGB")
        mixg.blend_type = "OVERLAY"
        mixg.inputs[0].default_value = 0.05
        mixg.location = (720, 0)
        ng.interface.new_socket("Image", in_out="OUTPUT", socket_type="NodeSocketColor")
        go = ng.nodes.new("NodeGroupOutput")
        go.location = (960, 0)
        ng.links.new(rl.outputs["Image"], glare.inputs["Image"])
        ng.links.new(glare.outputs["Image"], mixb.inputs["Color1"])
        ng.links.new(rl.outputs["Image"], blur.inputs["Image"])
        ng.links.new(blur.outputs["Image"], mixb.inputs["Color2"])
        ng.links.new(mixb.outputs["Color"], mixg.inputs["Color1"])
        ng.links.new(noise.outputs["Color"], mixg.inputs["Color2"])
        ng.links.new(mixg.outputs["Color"], go.inputs["Image"])
        print("COMP: bloom+diffusion+grain")
    except Exception as e:
        print("COMP failed:", type(e).__name__, e)


# ---------------------------------------------------------------------------
# Animation
# ---------------------------------------------------------------------------

# Pose library: bone -> (x, y, z) euler radians in XYZ, plus optional root loc.
# These are offsets from the A-pose rest. Tuned after --test-poses looks.

def _d2r(deg):
    return math.radians(deg)


POSES = {
    # Empirically tuned against single-axis probes of this armature
    # (upper_arm_R X is the lift axis: 0 = A-pose hang, -110 = raised point).
    "wake": {
        "hip": (_d2r(6), _d2r(4), _d2r(-4)),
        "spine": (_d2r(8), 0, 0),
        "chest": (_d2r(4), 0, 0),
        "neck": (_d2r(8), _d2r(2), 0),
        "head": (_d2r(18), _d2r(12), 0),
        "upper_arm_R": (_d2r(15), 0, _d2r(10)),
        "forearm_R": (_d2r(15), 0, 0),
        "upper_arm_L": (_d2r(15), 0, _d2r(-10)),
        "thigh_R": (_d2r(-6), 0, _d2r(3)),
        "shin_R": (_d2r(10), 0, 0),
        "dread_F": (_d2r(6), 0, 0),
        "shirt_hem": (_d2r(4), 0, 0),
    },
    "notice_glass": {
        "hip": (_d2r(2), _d2r(2), 0),
        "spine": (_d2r(4), 0, 0),
        "chest": (_d2r(2), 0, 0),
        "neck": (_d2r(2), _d2r(2), 0),
        "head": (_d2r(4), _d2r(8), 0),
        "shoulder_R": (_d2r(-4), 0, 0),
        "upper_arm_R": (_d2r(-20), 0, _d2r(4)),
        "forearm_R": (_d2r(25), 0, 0),
        "upper_arm_L": (_d2r(10), 0, _d2r(-8)),
        "dread_F": (_d2r(-2), 0, 0),
        "shirt_hem": (_d2r(2), 0, 0),
    },
    "arc_mid": {
        "hip": (0, _d2r(2), _d2r(-2)),
        "spine": (_d2r(2), 0, 0),
        "chest": (0, 0, 0),
        "neck": (_d2r(2), _d2r(2), 0),
        "head": (_d2r(4), _d2r(8), 0),
        "shoulder_R": (_d2r(-10), 0, 0),
        "upper_arm_R": (_d2r(-50), 0, _d2r(-8)),
        "forearm_R": (_d2r(35), 0, 0),
        "hand_R": (_d2r(-8), 0, 0),
        "upper_arm_L": (_d2r(8), 0, _d2r(-8)),
        "dread_F": (_d2r(-6), 0, 0),
        "dread_R": (_d2r(6), 0, 0),
        "shirt_hem": (_d2r(-3), 0, 0),
    },
    "anticipate": {
        "hip": (_d2r(4), _d2r(2), 0),
        "spine": (_d2r(4), 0, 0),
        "chest": (_d2r(2), 0, 0),
        "head": (_d2r(2), _d2r(6), 0),
        "shoulder_R": (_d2r(-15), 0, 0),
        "upper_arm_R": (_d2r(-70), 0, _d2r(-10)),
        "forearm_R": (_d2r(50), 0, 0),
        "hand_R": (_d2r(-12), 0, 0),
        "dread_F": (_d2r(4), 0, 0),
        "shirt_hem": (_d2r(4), 0, 0),
    },
    "point": {
        "hip": (0, _d2r(2), 0),
        "spine": (_d2r(-2), 0, 0),
        "chest": (_d2r(-2), 0, 0),
        "neck": (0, _d2r(2), 0),
        "head": (0, _d2r(2), 0),
        "shoulder_R": (_d2r(-20), 0, 0),
        "upper_arm_R": (_d2r(-110), 0, _d2r(-15)),
        "forearm_R": (_d2r(-20), 0, 0),
        "hand_R": (_d2r(-10), 0, 0),
        "index_R": (_d2r(-40), 0, 0),
        "upper_arm_L": (_d2r(8), 0, _d2r(-8)),
        "forearm_L": (_d2r(8), 0, 0),
        "dread_F": (0, 0, 0),
        "shirt_hem": (0, 0, 0),
    },
    "breath_in": {
        "hip": (0, _d2r(2), 0),
        "spine": (_d2r(-4), 0, 0),
        "chest": (_d2r(-4), 0, 0),
        "neck": (0, _d2r(2), 0),
        "head": (_d2r(-1), _d2r(2), 0),
        "shoulder_R": (_d2r(-22), 0, 0),
        "upper_arm_R": (_d2r(-110), 0, _d2r(-15)),
        "forearm_R": (_d2r(-20), 0, 0),
        "index_R": (_d2r(-40), 0, 0),
        "upper_arm_L": (_d2r(8), 0, _d2r(-8)),
        "dread_F": (_d2r(-3), 0, 0),
        "shirt_hem": (_d2r(-3), 0, 0),
    },
    "breath_out": {
        "hip": (_d2r(1), _d2r(2), 0),
        "spine": (0, 0, 0),
        "chest": (0, 0, 0),
        "head": (_d2r(1), _d2r(2), 0),
        "shoulder_R": (_d2r(-18), 0, 0),
        "upper_arm_R": (_d2r(-108), 0, _d2r(-15)),
        "forearm_R": (_d2r(-18), 0, 0),
        "index_R": (_d2r(-40), 0, 0),
        "upper_arm_L": (_d2r(10), 0, _d2r(-8)),
        "dread_F": (_d2r(3), 0, 0),
        "shirt_hem": (_d2r(3), 0, 0),
    },
    "notice_stand": {
        "hip": (0, _d2r(2), 0),
        "spine": (_d2r(-2), 0, 0),
        "chest": (_d2r(-2), 0, 0),
        "neck": (_d2r(-4), _d2r(-6), _d2r(4)),
        "head": (_d2r(-8), _d2r(-14), _d2r(8)),
        "shoulder_R": (_d2r(-20), 0, 0),
        "upper_arm_R": (_d2r(-110), 0, _d2r(-15)),
        "forearm_R": (_d2r(-20), 0, 0),
        "index_R": (_d2r(-40), 0, 0),
        "upper_arm_L": (_d2r(8), 0, _d2r(-8)),
        "dread_F": (_d2r(6), 0, _d2r(-4)),
        "dread_L": (0, 0, _d2r(6)),
        "shirt_hem": (0, 0, 0),
    },
}


def apply_pose(arm, pose, frame, interp="BEZIER", delay_bones=None, delay=0):
    """Key every bone named in the pose. delay_bones are keyed at frame+delay (follow-through)."""
    delay_bones = delay_bones or ()
    pb = arm.pose.bones
    pdata = pose
    # default zeros for unlisted bones so holds don't drift? We only key listed ones
    # and pre-key rest at frame 1 for all bones.
    for name, val in pdata.items():
        if name == "root":
            continue
        if name not in pb:
            continue
        fr = frame + (delay if name in delay_bones else 0)
        key_pose(pb[name], fr, val, interp=interp)
    if "root" in pdata:
        r = pdata["root"]
        # root is a bone — also key it
        if "root" in pb:
            if "rot" in r:
                fr = frame
                key_pose(pb["root"], fr, r["rot"], interp=interp)
            if "loc" in r:
                pb["root"].location = Vector(r["loc"])
                pb["root"].keyframe_insert("location", frame=frame)
        # and the armature object stays put; the root bone carries the offset


def key_rest_all(arm, frame=1):
    for pb in arm.pose.bones:
        pb.rotation_mode = "XYZ"
        pb.rotation_euler = (0, 0, 0)
        pb.keyframe_insert("rotation_euler", frame=frame)
        pb.location = (0, 0, 0)
        pb.keyframe_insert("location", frame=frame)


# Exposure plan (1-indexed inclusive).
# unique frames are the ones we must draw; others hold the previous unique.
EXPOSURES = []  # filled by plan_exposures()


def plan_exposures():
    """Return sorted unique frame numbers and a map frame->kind."""
    unique = set()
    kind = {}

    def add_range(a, b, step, k):
        for fr in range(a, b + 1, step):
            unique.add(fr)
            kind[fr] = k

    add_range(1, 48, 2, "douga")          # wake → notice glass
    unique.add(1); kind[1] = "genga"
    unique.add(48); kind[48] = "genga"
    add_range(49, 96, 2, "douga")         # arm begins / mid arc
    unique.add(96); kind[96] = "genga"
    add_range(97, 127, 2, "douga")        # up to anticipation
    unique.add(120); kind[120] = "genga"  # anticipate
    add_range(128, 144, 1, "douga")       # ones: snap to point + smears
    unique.add(144); kind[144] = "genga"
    # breath cycle of 24f on twos = 12 drawings, reused f145–288
    breath = list(range(1, 25, 2))  # 12 unique cycle frames, remapped later
    # we'll key a 24-frame cycle and let it loop via fcurves; unique stills:
    for fr in range(145, 289, 2):
        unique.add(fr)
        kind[fr] = "douga"
    unique.add(145); kind[145] = "genga"
    unique.add(288); kind[288] = "genga"
    add_range(289, 336, 1, "douga")       # ones: Stand rise / smears
    unique.add(289); kind[289] = "genga"
    unique.add(336); kind[336] = "genga"
    add_range(337, 432, 2, "douga")
    unique.add(432); kind[432] = "genga"
    add_range(433, 480, 2, "douga")
    unique.add(433); kind[433] = "genga"
    unique.add(480); kind[480] = "genga"
    return sorted(unique), kind


FOLLOW = ("dread_F", "dread_L", "dread_R", "dread_B", "shirt_hem")


def animate_quezada(arm, hand_card=None):
    key_rest_all(arm, 1)
    # Performance keys (genga). Douga are bezier inbetweens; ones in the snap
    # are explicit by dense genga around the snap.
    apply_pose(arm, POSES["wake"], 1, interp="BEZIER")
    apply_pose(arm, POSES["notice_glass"], 48, interp="BEZIER", delay_bones=FOLLOW, delay=3)
    apply_pose(arm, POSES["arc_mid"], 96, interp="BEZIER", delay_bones=FOLLOW, delay=3)
    apply_pose(arm, POSES["anticipate"], 120, interp="BEZIER", delay_bones=FOLLOW, delay=2)
    apply_pose(arm, POSES["point"], 144, interp="BEZIER", delay_bones=FOLLOW, delay=4)
    # breath loop f144–288: in at 168, 216, 264; out at 192, 240, 288
    for fr in (168, 216, 264):
        apply_pose(arm, POSES["breath_in"], fr, interp="BEZIER", delay_bones=FOLLOW, delay=2)
    for fr in (192, 240, 288):
        apply_pose(arm, POSES["breath_out"], fr, interp="BEZIER", delay_bones=FOLLOW, delay=2)
    # hold the point body through the Stand section, then notice
    apply_pose(arm, POSES["breath_out"], 432, interp="BEZIER")
    apply_pose(arm, POSES["notice_stand"], 456, interp="BEZIER", delay_bones=FOLLOW, delay=3)
    apply_pose(arm, POSES["notice_stand"], 480, interp="LINEAR")

    # Official pointing-hand card scales in as the arm reaches the point.
    if hand_card:
        key(hand_card, "scale", 1, (0, 0, 0), interp="CONSTANT")
        key(hand_card, "scale", 120, (0, 0, 0), interp="LINEAR")
        key(hand_card, "scale", 144, (1, 1, 1), interp="BEZIER")
        key(hand_card, "scale", 480, (1, 1, 1), interp="LINEAR")


def animate_stand(arm, body_root, wisps, smears, official_card, aura):
    """Stand is hidden until f289, forms on ones, lands in the point, then overlaps."""
    # Whole group scale/alpha via body_root empty
    key(body_root, "scale", 1, (0, 0, 0), interp="CONSTANT")
    key(body_root, "scale", 288, (0, 0, 0), interp="CONSTANT")
    key(body_root, "scale", 289, (0.15, 0.15, 0.35), interp="BEZIER")  # smear stretch
    key(body_root, "scale", 312, (0.7, 0.7, 1.25), interp="BEZIER")
    key(body_root, "scale", 336, (1.05, 1.05, 1.1), interp="BEZIER")
    key(body_root, "scale", 360, (1.0, 1.0, 1.0), interp="BEZIER")
    key(body_root, "scale", 480, (1.0, 1.0, 1.0), interp="LINEAR")

    # Pose: starts more "forming / arms in", then catches Quezada's point 12f late.
    # A compact forming pose:
    forming = {
        "spine": (_d2r(8), 0, 0),
        "chest": (_d2r(6), 0, 0),
        "head": (_d2r(10), 0, 0),
        "upper_arm_R": (_d2r(20), 0, _d2r(30)),
        "forearm_R": (_d2r(40), 0, 0),
        "upper_arm_L": (_d2r(20), 0, _d2r(-30)),
    }
    key_rest_all(arm, 289)
    apply_pose(arm, forming, 289, interp="BEZIER")
    apply_pose(arm, POSES["arc_mid"], 320, interp="BEZIER")
    apply_pose(arm, POSES["point"], 156, interp="BEZIER")  # 144+12, but hidden then
    apply_pose(arm, POSES["point"], 336, interp="BEZIER")
    apply_pose(arm, POSES["point"], 432, interp="BEZIER")
    apply_pose(arm, POSES["point"], 480, interp="LINEAR")

    # Official Stand card fades in as the form resolves. Hide the 3D proxy body
    # under it so we don't get a blown-out mannequin next to the sheet art.
    if official_card:
        key(official_card, "scale", 1, (0, 0, 0), interp="CONSTANT")
        key(official_card, "scale", 350, (0, 0, 0), interp="LINEAR")
        key(official_card, "scale", 400, (1, 1, 1), interp="BEZIER")
        key(official_card, "scale", 480, (1, 1, 1), interp="LINEAR")
        key(arm, "scale", 1, (1, 1, 1), interp="CONSTANT")
        key(arm, "scale", 360, (1, 1, 1), interp="LINEAR")
        key(arm, "scale", 400, (0, 0, 0), interp="BEZIER")

    # Wisps: jitter unique every drawing during forming
    for i, w in enumerate(wisps):
        key(w, "scale", 1, (0, 0, 0), interp="CONSTANT")
        key(w, "scale", 288, (0, 0, 0), interp="CONSTANT")
        for fr in range(289, 361, 1):
            t = (fr - 289) / 72.0
            s = (1.0 - t) * (0.4 + 0.3 * math.sin(fr * 0.7 + i)) 
            # they shrink as the body arrives
            key(w, "scale", fr, (s, s, s * 1.8), interp="LINEAR")
            # orbit inward
            ang = fr * 0.15 + i * 0.8
            rad = 0.45 * (1.0 - t)
            loc = (math.cos(ang) * rad, math.sin(ang) * rad * 0.4, 0.9 + 0.4 * math.sin(fr * 0.2 + i) + t * 0.3)
            key(w, "location", fr, loc, interp="LINEAR")
        key(w, "scale", 370, (0, 0, 0), interp="BEZIER")

    # Smear streaks on the rise
    for i, s in enumerate(smears):
        key(s, "scale", 1, (0, 0, 0), interp="CONSTANT")
        key(s, "scale", 288, (0, 0, 0), interp="CONSTANT")
        key(s, "scale", 289, (0.15, 0.15, 1.6 + i * 0.3), interp="LINEAR")
        key(s, "scale", 310, (0.08, 0.08, 1.1), interp="LINEAR")
        key(s, "scale", 336, (0, 0, 0), interp="BEZIER")

    # Aura cycle on ones/twos after resolve — unique every 2 frames
    if aura:
        for i, a in enumerate(aura):
            key(a, "scale", 1, (0, 0, 0), interp="CONSTANT")
            key(a, "scale", 335, (0, 0, 0), interp="LINEAR")
            for fr in range(336, 481, 2):
                ph = fr * 0.25 + i * 1.2
                sc = 0.85 + 0.25 * math.sin(ph)
                key(a, "scale", fr, (sc, sc, 1.1 + 0.2 * math.sin(ph + 1)), interp="LINEAR")
                a.rotation_euler = (0, ph * 0.15, 0)
                key(a, "rotation_euler", fr, (0, ph * 0.15, 0), interp="LINEAR")


def animate_stand_root_move(stand_root):
    """From behind the reflection into the overlap (hands) on the CU."""
    # start (in the mirror, behind the reflection)
    start = Vector((1.20, 1.28, 0.0))
    mid = Vector((1.22, 1.28, 0.0))
    overlap = Vector((1.26, 1.26, 0.02))  # behind the reflection, same pointing pose
    key(stand_root, "location", 289, start, interp="BEZIER")
    key(stand_root, "location", 432, mid, interp="BEZIER")
    key(stand_root, "location", 456, overlap, interp="BEZIER")
    key(stand_root, "location", 480, overlap, interp="LINEAR")


# ---------------------------------------------------------------------------
# Build
# ---------------------------------------------------------------------------

def build():
    OUT.mkdir(parents=True, exist_ok=True)
    scene = bpy.context.scene
    # clean default
    for obj in list(bpy.data.objects):
        bpy.data.objects.remove(obj, do_unlink=True)
    col = bpy.data.collections.new("CUT101_V3")
    scene.collection.children.link(col)

    engine = ensure_engine(scene)
    print("ENGINE", engine)
    scene.frame_start = 1
    scene.frame_end = FRAME_END
    scene.render.fps = FPS
    scene.render.resolution_x = 1920
    scene.render.resolution_y = 1080
    scene.render.resolution_percentage = 100
    scene.eevee.taa_render_samples = 2
    if hasattr(scene.eevee, "use_shadows"):
        scene.eevee.use_shadows = False
    if hasattr(scene.eevee, "use_bloom"):
        scene.eevee.use_bloom = True
    scene.view_settings.view_transform = "Standard"
    scene.view_settings.look = "None"
    scene.view_settings.exposure = 0.25
    scene.view_settings.gamma = 1.0
    world = scene.world or bpy.data.worlds.new("W")
    scene.world = world
    world.use_nodes = True
    bg = world.node_tree.nodes.get("Background")
    if bg:
        bg.inputs[0].default_value = (0.04, 0.04, 0.05, 1)
        bg.inputs[1].default_value = 0.15

    # Room plates (library v2)
    PLATE_W = 6.50
    PLATE_H = PLATE_W * (1440 / 2560)
    Z_CENTER = 0.28 * PLATE_H
    Y_BG, Y_SHAFT, Y_SHADOW, Y_FG = 1.70, 0.45, 0.20, -1.15
    plate("BG_ROOM", PLATES / "bg-room-v2.png", Y_BG, col, PLATE_W, Z_CENTER, emission=0.22)
    if (PLATES / "mid-shaft-v2.png").exists():
        plate("MID_SHAFT", PLATES / "mid-shaft-v2.png", Y_SHAFT, col, PLATE_W, Z_CENTER, emission=0.40)
    if (PLATES / "mid-shadow-v2.png").exists():
        plate("MID_SHADOW", PLATES / "mid-shadow-v2.png", Y_SHADOW, col, PLATE_W, Z_CENTER, emission=0.0)
    if (PLATES / "fg-bed-v2.png").exists():
        plate("FG_BED", PLATES / "fg-bed-v2.png", Y_FG, col, PLATE_W, Z_CENTER, emission=0.04)

    add_lights(col)

    # --- Quezada (the real body in the room) ---
    q_root = empty("QUEZADA_ROOT", (-0.55, 0.05, 0.0), col)
    q_root.rotation_euler = (0, 0, 0)
    q_arm = build_armature("QUEZADA", col)
    q_arm.parent = q_root
    q_mats = make_quezada_mats()
    print('BODY Q', flush=True)
    build_body("Q", q_arm, col, q_mats)
    print('BODY Q done', flush=True)
    add_face_cards("Q", q_arm, col, TEX)
    add_shirt_graphic("Q", q_arm, col, TEX)
    q_hand = add_point_hand_card("Q", q_arm, col, TEX)
    print('ANIM Q', flush=True)
    animate_quezada(q_arm, q_hand)
    print('ANIM Q done', flush=True)

    # --- Reflection: live collection instance, X-flipped, in the painted mirror.
    # (A second armature under a negative-scale parent tore the bind apart.)
    q_col = bpy.data.collections.new("QUEZADA_ONLY")
    scene.collection.children.link(q_col)

    def _move_to(obj, dest):
        for c in list(obj.users_collection):
            try:
                c.objects.unlink(obj)
            except Exception:
                pass
        if obj.name not in dest.objects:
            dest.objects.link(obj)

    _move_to(q_root, q_col)
    _move_to(q_arm, q_col)
    for obj in list(col.objects):
        walk = obj
        is_q = False
        while walk is not None:
            if walk in (q_arm, q_root) or walk.name == "QUEZADA":
                is_q = True
                break
            walk = walk.parent
        if is_q or obj.name.startswith("Q_"):
            _move_to(obj, q_col)
    # Arm smears are parented to q_root and should instance with him.

    r_root = empty("REFLECT_ROOT", (1.22, 1.12, 0.0), col)
    r_root.instance_type = "COLLECTION"
    r_root.instance_collection = q_col
    r_root.scale = (-0.88, 0.88, 0.88)
    # Dark glass veil so the instance reads as inside the mirror.
    veil_mat, nt = _new_mat("MIRROR_VEIL")
    outn = nt.nodes.new("ShaderNodeOutputMaterial")
    trans = nt.nodes.new("ShaderNodeBsdfTransparent")
    em = nt.nodes.new("ShaderNodeEmission")
    em.inputs["Color"].default_value = (0.08, 0.10, 0.14, 1)
    em.inputs["Strength"].default_value = 0.15
    mix = nt.nodes.new("ShaderNodeMixShader")
    mix.inputs["Fac"].default_value = 0.35
    nt.links.new(trans.outputs["BSDF"], mix.inputs[1])
    nt.links.new(em.outputs["Emission"], mix.inputs[2])
    nt.links.new(mix.outputs["Shader"], outn.inputs["Surface"])
    veil_mat.blend_method = "BLEND"
    if hasattr(veil_mat, "surface_render_method"):
        veil_mat.surface_render_method = "BLENDED"
    veil = add_plane("MIRROR_VEIL", 1.8, (1.22, 1.00, 1.05), col, veil_mat, rot=(math.radians(90), 0, 0))
    veil.scale = (0.85, 1.15, 1)

    # --- Stand (only in the mirror, behind the reflection) ---
    s_root = empty("STAND_ROOT", (1.15, 1.22, 0.0), col)
    s_root.scale = (0.95, 0.95, 0.95)
    s_arm = build_armature("STAND", col)
    s_arm.parent = s_root
    s_mats = make_stand_mats()
    build_body("ST", s_arm, col, s_mats, outline_thick=0.0)
    # official Stand art card, faded in on resolve, facing camera
    stand_mat, _ = image_mat("STAND_OFFICIAL", TEX / "stand_blue.png", emission=0.85)
    stand_card = add_plane("ST_official", 1.70, (0.0, -0.18, 0.95), col, stand_mat,
                           rot=(math.radians(90), 0, 0))
    stand_card.parent = s_root
    stand_card.scale = (0, 0, 0)

    # wisps + smears + aura, parented to s_root
    wisp_mat = emission_mat("WISP", (0.7, 0.9, 1.0, 1), 0.7)
    smear_mat = emission_mat("SMEAR", (0.55, 0.85, 1.0, 1), 0.6)
    wisps, smears, aura = [], [], []
    for i in range(10):
        w = add_sphere(f"ST_wisp_{i}", 0.06, (0, 0, 1.0), col, wisp_mat, segments=8)
        w.parent = s_root
        w.scale = (0, 0, 0)
        wisps.append(w)
    for i in range(4):
        s = add_cylinder(f"ST_smear_{i}", 0.04, 0.8, (0.05 * (i - 1.5), 0, 1.0), col, smear_mat, verts=8)
        s.parent = s_root
        s.scale = (0, 0, 0)
        smears.append(s)
    for i in range(6):
        ang = i * (2 * math.pi / 6)
        a = add_sphere(f"ST_aura_{i}", 0.18, (math.cos(ang) * 0.25, math.sin(ang) * 0.12, 0.9 + 0.2 * (i % 3)),
                       col, emission_mat(f"AURA_{i}", (0.5, 0.8, 1.0, 1), 0.35), segments=8)
        a.parent = s_root
        a.scale = (0, 0, 0)
        aura.append(a)

    print('ANIM S', flush=True)
    animate_stand(s_arm, s_root, wisps, smears, stand_card, aura)
    print('ANIM S done', flush=True)
    animate_stand_root_move(s_root)

    # Arm-rise smears on Quezada (ones, f128–144), parented to q_root
    arm_smear_mat = toon_mat("ARM_SMEAR", (0.9, 0.86, 0.82, 1), SKIN_SH, emission=0.2)
    for i in range(3):
        sm = add_cylinder(f"Q_arm_smear_{i}", 0.03, 0.55, (-0.35, -0.05, 1.55 + i * 0.08),
                          col, arm_smear_mat, rot=(0.2, 0, -0.4), verts=8)
        sm.parent = q_root
        # Left off: the smear capsules read as detached white chunks, not drawn smears.
        key(sm, "scale", 1, (0, 0, 0), interp="CONSTANT")
        key(sm, "scale", 480, (0, 0, 0), interp="CONSTANT")

    # Camera: MS eye-level 50 mm, slow push-in on the mirror, CU last 2 s.
    cam_data = bpy.data.cameras.new("CAM")
    cam_data.lens = 50
    cam_data.sensor_width = 36
    cam = bpy.data.objects.new("CAM", cam_data)
    col.objects.link(cam)
    scene.camera = cam
    target = empty("CAM_TARGET", (0.25, 0.7, 1.35), col)
    cns = cam.constraints.new("TRACK_TO")
    cns.target = target
    cns.track_axis = "TRACK_NEGATIVE_Z"
    cns.up_axis = "UP_Y"

    def cam_keys(frame, loc, tgt, interp="LINEAR"):
        key(cam, "location", frame, Vector(loc), interp=interp)
        key(target, "location", frame, Vector(tgt), interp=interp)

    cam_keys(1, (0.05, -3.40, 1.48), (0.20, 0.80, 1.28), interp="LINEAR")
    cam_keys(144, (0.15, -3.10, 1.48), (0.30, 0.85, 1.32), interp="LINEAR")
    cam_keys(432, (0.40, -2.55, 1.48), (0.85, 1.00, 1.35), interp="LINEAR")
    # CU of the glass: reflection + Stand together, not a crop that buries the face in the Stand.
    cam_keys(480, (0.70, -2.05, 1.52), (1.05, 1.10, 1.42), interp="LINEAR")

    add_compositor(scene)

    # World of exposures for the renderer / timesheet
    unique, kinds = plan_exposures()
    (OUT / "exposures.json").write_text(json.dumps({
        "unique": unique,
        "kinds": {str(k): v for k, v in kinds.items()},
        "genga": [f for f, k in kinds.items() if k == "genga"],
        "n_unique": len(unique),
        "n_genga": sum(1 for v in kinds.values() if v == "genga"),
        "n_douga": sum(1 for v in kinds.values() if v == "douga"),
    }, indent=2))
    print(f"EXPOSURES unique={len(unique)} genga={sum(1 for v in kinds.values() if v=='genga')}")

    bpy.ops.wm.save_as_mainfile(filepath=str(BLEND))
    print(f"SAVED {BLEND}")

    if A["test_poses"]:
        render_test_poses(scene, cam)


def render_test_poses(scene, cam):
    """Render a handful of genga from the shot camera so we can look before the full cut."""
    dest = OUT / "test-poses"
    dest.mkdir(parents=True, exist_ok=True)
    scene.render.image_settings.file_format = "JPEG"
    scene.render.image_settings.quality = 90
    scene.render.resolution_x = 1280
    scene.render.resolution_y = 720
    picks = [1, 48, 96, 120, 144, 216, 336, 456]
    for fr in picks:
        scene.frame_set(fr)
        path = dest / f"f{fr:04d}.jpg"
        scene.render.filepath = str(path.with_suffix(""))
        bpy.ops.render.render(write_still=True)
        print("TEST_POSE", path, path.exists())
    print("TEST_POSES_DONE", dest)


if __name__ == "__main__":
    build()
    print("SCENE-READY")
