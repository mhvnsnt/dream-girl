#!/usr/bin/env python3
"""JANAE 3D BUILD v0 — Dream Girl. MPFB body + GNM head + toon/GP 2D look.

Run (Blender 5.2.4, headless):
  xvfb-run -a env -u PYTHONPATH <blender-5.2.4> -b --python build_janae.py -- \
      --params janae_params.json --outdir renders --blend janae_v0.blend

Pipeline: MPFB2 human (macro + detail targets from janae_params.json, baked)
-> MPFB head removed at the neck -> GNM Head v3 (identity params from
janae_gnm_params.json, regenerated from the hash-gated weights) attached ->
hair v0 shell -> toon materials (Shader-to-RGB) -> Grease Pencil Line Art ->
turnaround proof renders + MEASURE lines for the proportion gate.

Proportions are RELATIVE to her sheets of record; no height stat is claimed
(staging scale only). Tattoo sleeve / piercings / stiletto nails are a later
texture pass, deliberately absent in v0.
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np

# ---------------------------------------------------------------- args / io
argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--params", default="janae_params.json")
ap.add_argument("--outdir", default="renders")
ap.add_argument("--blend", default="janae_v0.blend")
ap.add_argument("--views", default="front,threeq,side,back")
ap.add_argument("--weights", default=os.path.expanduser("~/.cache/wh-gnm/v3_0/gnm_head.npz"))
args = ap.parse_args(argv)
HERE = os.path.dirname(os.path.abspath(__file__))
PARAMS = json.load(open(os.path.join(HERE, args.params)))
os.makedirs(os.path.join(HERE, args.outdir), exist_ok=True)

EXPECTED_SIZE = 53328601
EXPECTED_SHA256 = "61d78bbfb4ad8e0b38495804a4caef3214d3df00f8c3f68761e63b41ce3747eb"


def verify_weights(path):
    if os.path.getsize(path) != EXPECTED_SIZE:
        raise RuntimeError("GNM weights size mismatch — refusing to build")
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    if h.hexdigest() != EXPECTED_SHA256:
        raise RuntimeError("GNM weights SHA-256 mismatch — refusing to build")
    print("BUILD: GNM weights gate PASS")


# ---------------------------------------------------------------- MPFB body
sys.path.insert(0, os.path.expanduser("~/.config/blender/5.2/extensions/user_default"))
import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402

_MPFB_USER = os.path.expanduser("~/.config/mpfb-user-data")
os.makedirs(_MPFB_USER, exist_ok=True)
try:
    bpy.utils.extension_path_user = lambda package, **kw: _MPFB_USER  # noqa: E731
except Exception:
    pass
import mpfb  # noqa: E402

mpfb.get_preference = lambda name: None  # noqa: E731
mpfb.register()
from mpfb.entities.objectproperties import HumanObjectProperties  # noqa: E402
from mpfb.services.humanservice import HumanService  # noqa: E402
from mpfb.services.locationservice import LocationService  # noqa: E402
from mpfb.services.targetservice import TargetService  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)
body = HumanService.create_human()
body.name = "JanaeBody"
for k, v in PARAMS["mpfb"]["macro"].items():
    HumanObjectProperties.set_value(k, float(v), entity_reference=body)
TargetService.reapply_macro_details(body)
TARGETS_ROOT = str(LocationService.get_mpfb_data("targets"))
for rel, w in PARAMS["mpfb"]["targets"]:
    sub, name = rel.split("/", 1)
    path = os.path.join(TARGETS_ROOT, sub, name + ".target.gz")
    if not os.path.exists(path):
        path = os.path.join(TARGETS_ROOT, sub, name + ".target")
    TargetService.load_target(body, path, weight=float(w))
    print("BUILD: target", rel, w)
TargetService.bake_targets(body)

# body width warp (parametric, from janae_params.json): MPFB targets
# saturate ~10% short of her sheet widths; widen x by height fraction.
_warp = PARAMS.get("body_width_warp", {}).get("control_points")
if _warp:
    _cp = np.array(_warp, dtype=np.float64)
    _bv0 = np.empty(len(body.data.vertices) * 3)
    body.data.vertices.foreach_get("co", _bv0)
    _bv0 = _bv0.reshape(-1, 3)
    _fr = (_bv0[:, 2] - _bv0[:, 2].min()) / max(1e-6, _bv0[:, 2].max() - _bv0[:, 2].min())
    _fac = np.interp(_fr, _cp[:, 0], _cp[:, 1])
    _bv0[:, 0] = _bv0[:, 0] * _fac
    body.data.vertices.foreach_set("co", _bv0.ravel())
    body.data.update()
    print("BUILD: body width warp applied (max x%.2f at waist band)" % float(_fac.max()))
bpy.context.view_layer.update()

# pose the arms down toward her sheet stance (arms hang along the body),
# then apply as rest pose and drop the armature — v0 is a static base;
# the show rig is a later pass.
try:
    from mpfb.services.rigservice import RigService
    arm_obj = HumanService.add_builtin_rig(body, "default")
    if arm_obj is not None:
        from mathutils import Quaternion as _Q
        for pb in arm_obj.pose.bones:
            pb.rotation_mode = "QUATERNION"
        for side, sgn in (("L", 1.0), ("R", -1.0)):
            cand = [pb for pb in arm_obj.pose.bones
                    if "upperarm" in pb.name.lower() and pb.name.endswith("." + side)]
            if not cand:
                cand = [pb for pb in arm_obj.pose.bones
                        if "upperarm" in pb.name.lower() and (("l-" if side == "L" else "r-") in pb.name.lower() or ("_l" if side == "L" else "_r") in pb.name.lower())]
            if cand:
                pb = sorted(cand, key=lambda b: len(b.name))[0]
                v_rest = (pb.tail - pb.head)
                v_rest.normalize()
                v_tgt = Vector((sgn * 0.30, v_rest.y, -0.95))
                v_tgt.normalize()
                q_arm = v_rest.rotation_difference(v_tgt)
                q_rest = pb.bone.matrix_local.to_quaternion()
                pb.rotation_quaternion = q_rest.inverted() @ q_arm @ q_rest
                print("BUILD: posed arm down:", pb.name)
        bpy.context.view_layer.update()
        RigService.apply_pose_as_rest_pose(arm_obj)
        bpy.data.objects.remove(arm_obj, do_unlink=True)
        for m in list(body.modifiers):
            if m.type == "ARMATURE":
                body.modifiers.remove(m)
        bpy.context.view_layer.update()
        print("BUILD: arms-down pose applied")
    else:
        print("BUILD: rig unavailable — arms stay at MPFB rest")
except Exception as e:
    print("BUILD: arms pose skipped:", type(e).__name__, str(e)[:160])


def mesh_np(obj):
    vs = np.empty(len(obj.data.vertices) * 3, dtype=np.float64)
    obj.data.vertices.foreach_get("co", vs)
    return vs.reshape(-1, 3)


def group_mask(obj, name):
    gi = obj.vertex_groups.get(name)
    if gi is None:
        return np.zeros(len(obj.data.vertices), dtype=bool)
    m = np.zeros(len(obj.data.vertices), dtype=bool)
    for v in obj.data.vertices:
        for g in v.groups:
            if g.group == gi.index and g.weight > 0.5:
                m[v.index] = True
                break
    return m


vs = mesh_np(body)
body_mask = group_mask(body, "body")
bv = vs[body_mask]
zmin, zmax = bv[:, 2].min(), bv[:, 2].max()
H = zmax - zmin
print(f"BUILD: body height {H:.3f} (sole {zmin:.3f} crown {zmax:.3f})")


def cluster_width(band_vs, gap=0.045):
    """Widest contiguous x-cluster and the cluster containing x=0."""
    if len(band_vs) == 0:
        return 0.0, 0.0
    xs = np.sort(band_vs[:, 0])
    splits = np.where(np.diff(xs) > gap)[0]
    clusters = np.split(xs, splits + 1)
    widest = max(c.max() - c.min() for c in clusters)
    centre = [c for c in clusters if c.min() <= 0.0 <= c.max()]
    centre_w = (centre[0].max() - centre[0].min()) if centre else 0.0
    return float(widest), float(centre_w)


print("BUILD: proportion gate runs on the front render (measure_render.py)")

# neck cut: narrowest body width in 0.86H..0.93H
best = None
for f in np.arange(0.86, 0.935, 0.004):
    band = bv[np.abs(bv[:, 2] - (zmin + f * H)) < 0.005 * H]
    if len(band) > 20:
        w = band[:, 0].max() - band[:, 0].min()
        if best is None or w < best[1]:
            best = (zmin + f * H, w)
cut_z = best[0] + 0.004 * H
neck_centre = bv[(bv[:, 2] <= best[0]) & (bv[:, 2] > best[0] - 0.03)][:, :2].mean(0)
print(f"BUILD: neck narrow z={best[0]:.3f} w={best[1]:.3f}; cut at {cut_z:.3f}; neck centre xy={neck_centre.round(3)}")

# delete everything above the cut (MPFB head + helpers up there)
bpy.context.view_layer.objects.active = body
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="DESELECT")
bpy.ops.object.mode_set(mode="OBJECT")
keep = vs[:, 2] <= cut_z
for v in body.data.vertices:
    v.select = not keep[v.index]
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.delete(type="VERT")
bpy.ops.object.mode_set(mode="OBJECT")
print("BUILD: body verts after head cut:", len(body.data.vertices))

# taper the top 30 mm of the body ring inward so the open neck edge hugs
# the GNM neck instead of poking past it (the "throat fin" artifact)
_bv2 = np.empty(len(body.data.vertices) * 3)
body.data.vertices.foreach_get("co", _bv2)
_bv2 = _bv2.reshape(-1, 3)
_band = (_bv2[:, 2] > cut_z - 0.03) & (_bv2[:, 2] <= cut_z + 0.001)
_t = (_bv2[_band, 2] - (cut_z - 0.03)) / 0.03
_f = 1.0 - 0.10 * np.clip(_t, 0.0, 1.0)
_bv2[_band, 0] = neck_centre[0] + (_bv2[_band, 0] - neck_centre[0]) * _f
_bv2[_band, 1] = neck_centre[1] + (_bv2[_band, 1] - neck_centre[1]) * _f
body.data.vertices.foreach_set("co", _bv2.ravel())
body.data.update()
print("BUILD: neck ring tapered, verts in band:", int(_band.sum()))

# ---------------------------------------------------------------- GNM head
verify_weights(args.weights)
gparams = json.load(open(os.path.join(HERE, PARAMS["gnm_params_file"])))
d = np.load(args.weights, allow_pickle=False)
template = np.asarray(d["template_vertex_positions"], dtype=np.float64)
basis = np.asarray(d["vertex_identity_basis"], dtype=np.float64)
tris = np.asarray(d["triangles"], dtype=np.int64)
groups = np.asarray(d["vertex_groups"])
gnames = [str(n) for n in d["vertex_group_names"]]
ident = np.array(gparams["identity_params"], dtype=np.float64)
verts = template + np.einsum("i,ivj->vj", ident, basis)


def gmask(name):
    return groups[gnames.index(name)] > 0.5


skin_m = gmask("skin")
# scale: crown->chin should read ~0.133 of the final total height
chin_y = verts[gmask("chin_region")][:, 1].min()
crown_y = verts[skin_m][:, 1].max()
neckbase = verts[skin_m & (verts[:, 1] > 0.12) & (verts[:, 1] < 0.17)]
neck_c = neckbase.mean(0)
# tuck the GNM neck bib (y < 0.17, a wide shoulder flange) radially inward
# so it hides INSIDE the body; the head emerges from the body's neck cut.
# (v0 join: a faint seam line can remain — welded join is a rig-pass item.)
_tk = verts[:, 1] < 0.17
verts[_tk, 0] = neck_c[0] + (verts[_tk, 0] - neck_c[0]) * 0.82
verts[_tk, 2] = neck_c[2] + (verts[_tk, 2] - neck_c[2]) * 0.82
TOTAL = float(PARAMS["staging_total_height_m"])
sink = 0.085
# sheet of record: head (crown->chin) = 0.133 of total height; the body
# sole->cut fills the rest, so the head scale follows from the body size.
HEAD_SHARE = 0.133
total_natural = cut_z / (1.0 - HEAD_SHARE)
s = (HEAD_SHARE * total_natural) / (crown_y - chin_y)
print(f"BUILD: GNM scale {s:.3f} (chin {chin_y:.3f} crown {crown_y:.3f} neckbase c {neck_c.round(3)}); natural total {total_natural:.3f}")
# GNM (x, y-up, z-fwd) -> Blender (x, -z, y): head ends facing -Y like the body
hv = np.empty_like(verts)
hv[:, 0] = verts[:, 0] * s + neck_centre[0] - neck_c[0] * s
hv[:, 1] = -verts[:, 2] * s + neck_centre[1] + neck_c[2] * s
hv[:, 2] = verts[:, 1] * s + (cut_z - sink) - 0.10 * s

head_mesh = bpy.data.meshes.new("JanaeHeadMesh")
head_mesh.from_pydata([tuple(v) for v in hv], [], [tuple(t) for t in tris])
head_mesh.update()
head = bpy.data.objects.new("JanaeHead", head_mesh)
bpy.context.scene.collection.objects.link(head)
for name in gnames:
    vg = head.vertex_groups.new(name=name)
    idx = np.where(groups[gnames.index(name)] > 0.5)[0]
    for i in idx:
        vg.add([int(i)], float(groups[gnames.index(name)][i]), "REPLACE")
print("BUILD: GNM head placed; crown z =", hv[:, 2].max().round(3))
total_natural = float(hv[:, 2].max())  # actual assembled height (sole ~0)

# ---------------------------------------------------------------- hair v0
# scalp cap from real head verts + procedural back curtain + front strands.
hn = np.zeros_like(hv)
for tri in tris:
    a, b, c = hv[tri[0]], hv[tri[1]], hv[tri[2]]
    n = np.cross(b - a, c - a)
    for i in tri:
        hn[i] += n
hn /= (np.linalg.norm(hn, axis=1, keepdims=True) + 1e-12)
# work in GNM local frame for readability
lv = verts
scalp = skin_m & ((lv[:, 1] > 0.312) | ((lv[:, 2] < 0.055) & (lv[:, 1] > 0.225)))
cap_idx = np.where(scalp)[0]
cap_tris = [t for t in tris if scalp[t[0]] and scalp[t[1]] and scalp[t[2]]]
cap_v = hv[cap_idx] + hn[cap_idx] * 0.010
remap = {old: new for new, old in enumerate(cap_idx)}
hair_verts = [tuple(v) for v in cap_v]
hair_faces = [tuple(remap[i] for i in t) for t in cap_tris]
# back curtain: rings in Blender space, from the crown down her back.
# She faces -Y, so her back is +Y. Cross-sections bulge backward (+Y).
base_off = len(hair_verts)
NSEG = 14
crown_z = float(hv[:, 2].max())
drops = [0.0, 0.09, 0.18, 0.27, 0.36, 0.45, 0.52]
for ri, drop in enumerate(drops):
    t = drop / drops[-1]
    # A-line drape: full at the crown, tapering toward the ends (the old
    # near-constant width read as a black rectangle from behind)
    w_half = (0.118 + 0.012 * np.sin(t * np.pi) - 0.048 * t) * s
    back_y = neck_centre[1] + (0.055 + 0.075 * t) * s
    zz = crown_z - 0.055 * s - drop * s
    for si in range(NSEG + 1):
        ang = np.pi * (si / NSEG)
        bx = neck_centre[0] + w_half * np.cos(ang)
        by = back_y + 0.045 * s * np.sin(ang) * (1.0 - 0.4 * t)
        hair_verts.append((bx, by, zz))
# backing shell (full, 10 mm toward the BACK so it never pokes past the
# cap from the front) so the front shell's strand gaps read as hair
# separations, not skin showing through
back_off = len(hair_verts)
for ri, drop in enumerate(drops):
    t = drop / drops[-1]
    w_half = (0.118 + 0.012 * np.sin(t * np.pi) - 0.048 * t) * s
    back_y = neck_centre[1] + (0.055 + 0.075 * t) * s
    zz = crown_z - 0.055 * s - drop * s
    for si in range(NSEG + 1):
        ang = np.pi * (si / NSEG)
        bx = neck_centre[0] + w_half * np.cos(ang)
        by = back_y + 0.045 * s * np.sin(ang) * (1.0 - 0.4 * t) + 0.010
        hair_verts.append((bx, by, zz))
for ri in range(len(drops) - 1):
    for si in range(NSEG):
        a = back_off + ri * (NSEG + 1) + si
        b = a + 1
        c = a + NSEG + 1
        dd = c + 1
        hair_faces.append((a, c, b))
        hair_faces.append((b, c, dd))
# front shell with strand-separation gaps (skip one segment column at
# si = 3, 6, 9, 12 so the curtain reads as hair, not a slab)
for ri in range(len(drops) - 1):
    for si in range(NSEG):
        if si in (3, 6, 9, 12):
            continue
        a = base_off + ri * (NSEG + 1) + si
        b = a + 1
        c = a + NSEG + 1
        dd = c + 1
        hair_faces.append((a, c, b))
        hair_faces.append((b, c, dd))
# front strands: tapered strips beside the face
for sgn in (1, -1):
    off = len(hair_verts)
    strand = [(0.058, 0.345, 0.056), (0.057, 0.29, 0.070), (0.056, 0.235, 0.078),
              (0.055, 0.185, 0.076), (0.053, 0.10, 0.064), (0.052, 0.02, 0.050),
              (0.051, -0.03, 0.040)]
    wid = [0.026, 0.030, 0.030, 0.027, 0.025, 0.022, 0.016]
    # double-layer ribbon (front/back offset in local z) so the strand has
    # visible thickness from the side instead of reading as a wire
    for (lx, ly, lz), w in zip(strand, wid):
        for dz in (-0.005, 0.005):
            for dx in (-w / 2, w / 2):
                gx = (lx + dx) * sgn
                bx = gx * s + neck_centre[0] - neck_c[0] * s
                by = -(lz + dz) * s + neck_centre[1] + neck_c[2] * s
                bz = ly * s + (cut_z - sink) - 0.10 * s
                hair_verts.append((bx, by, bz))
    for ri in range(len(strand) - 1):
        a = off + ri * 4
        for q in (0, 2):  # front + back ribbons
            hair_faces.append((a + q, a + q + 4, a + q + 1))
            hair_faces.append((a + q + 1, a + q + 4, a + q + 5))
        hair_faces.append((a, a + 4, a + 2))          # outer edge
        hair_faces.append((a + 2, a + 4, a + 6))
        hair_faces.append((a + 1, a + 3, a + 5))      # inner edge
        hair_faces.append((a + 3, a + 7, a + 5))
hair_mesh = bpy.data.meshes.new("JanaeHairMesh")
hair_mesh.from_pydata(hair_verts, [], hair_faces)
hair_mesh.update()
hair = bpy.data.objects.new("JanaeHair_v0", hair_mesh)
bpy.context.scene.collection.objects.link(hair)
print("BUILD: hair v0 verts:", len(hair_verts))

# ---------------------------------------------------------------- materials
def srgb(c):
    """colour params are authored in sRGB; Blender node colours are linear.
    Feeding sRGB values straight in washes everything pale — convert."""
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


def toon_material(name, base, shadow):
    base, shadow = srgb(base), srgb(shadow)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    nt = mat.node_tree
    nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    emi = nt.nodes.new("ShaderNodeEmission")
    emi.inputs["Strength"].default_value = 1.0
    ramp = nt.nodes.new("ShaderNodeValToRGB")
    ramp.color_ramp.interpolation = "CONSTANT"
    ramp.color_ramp.elements[0].position = 0.0
    ramp.color_ramp.elements[0].color = (*shadow, 1.0)
    ramp.color_ramp.elements[1].position = 0.30
    ramp.color_ramp.elements[1].color = (*base, 1.0)
    s2rgb = nt.nodes.new("ShaderNodeShaderToRGB")
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse")
    dif.inputs["Color"].default_value = (*base, 1.0)
    dif.inputs["Roughness"].default_value = 1.0
    nt.links.new(dif.outputs["BSDF"], s2rgb.inputs["Shader"])
    nt.links.new(s2rgb.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], emi.inputs["Color"])
    nt.links.new(emi.outputs["Emission"], out.inputs["Surface"])
    return mat


def flat_material(name, color):
    color = srgb(color)
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    emi = mat.node_tree.nodes.get("Emission") or mat.node_tree.nodes.new("ShaderNodeEmission")
    for n in list(mat.node_tree.nodes):
        if n.type not in ("OUTPUT_MATERIAL", "EMISSION"):
            mat.node_tree.nodes.remove(n)
    out = mat.node_tree.nodes.get("Material Output")
    emi.inputs["Color"].default_value = (*color, 1.0)
    emi.inputs["Strength"].default_value = 1.0
    mat.node_tree.links.new(emi.outputs["Emission"], out.inputs["Surface"])
    return mat


skin_mat = toon_material("JanaeSkin_toon", PARAMS["skin"]["base_srgb"], PARAMS["skin"]["shadow_srgb"])
hair_mat = toon_material("JanaeHair_toon", PARAMS["hair"]["color_srgb"],
                         [c * 0.5 for c in PARAMS["hair"]["color_srgb"]])
sclera_mat = flat_material("EyeWhite", (0.96, 0.95, 0.93))
iris_mat = flat_material("IrisDark", (0.05, 0.03, 0.02))
teeth_mat = flat_material("Teeth", (0.94, 0.92, 0.88))
mouth_mat = flat_material("MouthDark", (0.16, 0.07, 0.06))

body.data.materials.clear()
body.data.materials.append(skin_mat)
hair.data.materials.append(hair_mat)
head.data.materials.clear()
for m in (skin_mat, sclera_mat, iris_mat, teeth_mat, mouth_mat):
    head.data.materials.append(m)
sclera_g = set(np.where(gmask("scleras"))[0].tolist())
iris_g = set(np.where(gmask("irises") | gmask("pupils"))[0].tolist())
teeth_g = set(np.where(gmask("upper_teeth_and_gums") | gmask("lower_teeth_and_gums"))[0].tolist())
mouth_g = set(np.where(gmask("tongue") | gmask("mouth_sock"))[0].tolist())
for poly in head.data.polygons:
    vs_idx = poly.vertices
    if all(v in sclera_g for v in vs_idx):
        poly.material_index = 1
    elif all(v in iris_g for v in vs_idx):
        poly.material_index = 2
    elif all(v in teeth_g for v in vs_idx):
        poly.material_index = 3
    elif all(v in mouth_g for v in vs_idx):
        poly.material_index = 4
print("BUILD: materials assigned")

# ---------------------------------------------------------------- lights / GP
scene = bpy.context.scene
scene.render.engine = "BLENDER_EEVEE"
scene.view_settings.view_transform = "Standard"
scene.render.film_transparent = False
world = bpy.data.worlds.new("W")
scene.world = world
world.use_nodes = True
world.node_tree.nodes["Background"].inputs[0].default_value = (*srgb((0.93, 0.83, 0.83)), 1.0)
world.node_tree.nodes["Background"].inputs[1].default_value = 1.0


def sun(name, energy, rot, loc=(0, 0, 3)):
    ld = bpy.data.lights.new(name, "SUN")
    ld.energy = energy
    lo = bpy.data.objects.new(name, ld)
    lo.rotation_euler = rot
    lo.location = loc
    scene.collection.objects.link(lo)
    return lo


sun("KeySun", 4.2, (0.85, 0.2, -1.05))
sun("FillSun", 0.55, (1.1, -0.3, 2.4))

coll = bpy.data.collections.new("JanaeRig")
scene.collection.children.link(coll)
for ob in (body, head, hair):
    for c in list(ob.users_collection):
        c.objects.unlink(ob)
    coll.objects.link(ob)

bpy.ops.object.grease_pencil_add(type="EMPTY")
gp = bpy.context.active_object
gp.name = "JanaeLineArt"
mod = gp.modifiers.new(name="LineArt", type="LINEART")
mod.source_type = "COLLECTION"
mod.source_collection = coll
mod.target_layer = gp.data.layers[0].name
if len(gp.data.materials) == 0:
    black = bpy.data.materials.new("LineBlack")
    try:
        bpy.data.materials.create_gpencil_data(black)
    except Exception as e:
        print("BUILD: gpencil material data note:", e)
    gp.data.materials.append(black)
try:
    mod.target_material = gp.data.materials[0]
except Exception as e:
    print("BUILD: lineart target_material set failed:", e)
mod.radius = 0.004  # GPv3 line art radius is in METRES (default 0.0025); 1.6 painted the frame black
mod.opacity = 1.0
print("BUILD: line art wired")

# uniform rescale to the staging height (proportions untouched)
k = TOTAL / total_natural
for ob in (body, head, hair):
    ob.scale = (k, k, k)
bpy.context.view_layer.update()
# bake the staging scale into the meshes so the saved file is clean
bpy.ops.object.select_all(action="DESELECT")
for ob in (body, head, hair):
    ob.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
bpy.ops.object.select_all(action="DESELECT")
print(f"BUILD: staging rescale x{k:.3f} -> total height {TOTAL:.2f} m")

# ---------------------------------------------------------------- cameras/render
scene.render.resolution_x = 700
scene.render.resolution_y = 1000
scene.render.image_settings.file_format = "PNG"
mid_z = TOTAL * 0.52
dist = 3.4


def shot(name, loc, rot):
    cd = bpy.data.cameras.new(name)
    cd.type = "ORTHO"
    cd.ortho_scale = TOTAL * 1.12
    co = bpy.data.objects.new(name, cd)
    co.location = loc
    co.rotation_euler = rot
    scene.collection.objects.link(co)
    scene.camera = co
    scene.render.filepath = os.path.join(HERE, args.outdir, name + ".png")
    bpy.ops.render.render(write_still=True)
    print("BUILD: rendered", name)


from math import radians  # noqa: E402

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(HERE, args.blend))
print("BUILD: saved", args.blend)
VIEWS = set(args.views.split(","))
if "front" in VIEWS:
    shot("front", (neck_centre[0], -dist, mid_z), (radians(90), 0, 0))
if "threeq" in VIEWS:
    shot("threeq", (neck_centre[0] - dist * 0.72, -dist * 0.72, mid_z), (radians(90), 0, radians(-45)))
if "side" in VIEWS:
    shot("side", (neck_centre[0] - dist, neck_centre[1], mid_z), (radians(90), 0, radians(-90)))
if "back" in VIEWS:
    shot("back", (neck_centre[0], dist, mid_z), (radians(90), 0, radians(180)))

hv2 = mesh_np(head)
print(f"MEASURE assembled: bodyH={H:.3f} crown={max(hv2[:, 2].max(), cut_z):.3f} total_target={TOTAL}")
