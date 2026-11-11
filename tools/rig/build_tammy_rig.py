#!/usr/bin/env python3
"""TAMMY FUDO — turnable 3D-that-reads-2D anime rig (Dream Girl).

Run headless (Blender 5.2.x, MPFB 2.0.18 extension installed by
tools/rig/setup_rig_toolchain.sh):
  <blender> -b --factory-startup -P tools/rig/build_tammy_rig.py -- [--out rig/tammy-3d/tammy_rig_v1.blend]

Donor-first build:
  * BODY  = MPFB 2.0.18 (MakeHuman; CC0 assets) parametric human, macros from
            rig/tammy-3d/tammy_params.json; MPFB "default" deform skeleton
            (163 bones, auto-weights from MPFB) reused, facial bones merged
            into the head (the face is 2D).
  * FACE  = the OWNER's rig-kit pieces (designs/tammy-rigkit-baseheads-hair-
            OWNER-20261111.jpg, extracted in episodes/ep01/cut001r-tammy-puppet/
            pieces-v2/kit/) packed into sprite atlases by make_face_atlases.py
            and slid over the 3D face with UV-offset drivers (Gumball / Wind
            Waker / Animal Crossing method). No AI face, ever.
  * LOOK  = art-directed toon shader (N.L against a rig-owned key-light
            direction -> constant 3-tone ramp, Xrd-style vertex-colour shadow
            bias), proxy-sphere normal transfer on face + hair (Guilty Gear Xrd
            normal editing), inverted-hull outlines (Solidify flip + backface
            culling), optional GP Line Art.
Everything lives in ONE collection "TAMMY_RIG" under one root control
(armature "TAMMY_rig", bone "root") so shots can Link/Append it.
"""
import json
import math
import os
import sys

import bpy
import bmesh
import numpy as np
from mathutils import Matrix, Quaternion, Vector

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
REPO = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
RIGDIR = os.path.join(REPO, "rig", "tammy-3d")
OUT = os.path.join(RIGDIR, "tammy_rig_v1.blend")
for i, a in enumerate(argv):
    if a == "--out":
        OUT = os.path.abspath(argv[i + 1])
P = json.load(open(os.path.join(RIGDIR, "tammy_params.json")))
ATLAS = json.load(open(os.path.join(RIGDIR, "textures", "face_atlas.json")))
COL = P["colors_srgb"]


def lin(c):
    return tuple(((x / 12.92) if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4) for x in c)


def log(*a):
    print("RIG:", *a, flush=True)


# ------------------------------------------------------------------ MPFB
EXT = os.environ.get("MPFB_EXT_DIR", os.path.expanduser("~/.config/blender/%d.%d/extensions/user_default" % bpy.app.version[:2]))
sys.path.insert(0, EXT)
_U = os.path.expanduser("~/.config/mpfb-user-data")
os.makedirs(_U, exist_ok=True)
bpy.utils.extension_path_user = lambda package, **kw: _U  # noqa: E731
import mpfb  # noqa: E402

mpfb.get_preference = lambda name: None  # noqa: E731
mpfb.register()
from mpfb.entities.objectproperties import HumanObjectProperties  # noqa: E402
from mpfb.services.humanservice import HumanService  # noqa: E402
from mpfb.services.locationservice import LocationService  # noqa: E402
from mpfb.services.rigservice import RigService  # noqa: E402
from mpfb.services.targetservice import TargetService  # noqa: E402

bpy.ops.wm.read_factory_settings(use_empty=True)
scene = bpy.context.scene

body = HumanService.create_human()
for k, v in P["mpfb"]["macro"].items():
    HumanObjectProperties.set_value(k, float(v), entity_reference=body)
TargetService.reapply_macro_details(body)
TROOT = str(LocationService.get_mpfb_data("targets"))
for rel, w in P["mpfb"]["targets"]:
    sub, name = rel.split("/", 1)
    path = None
    for ext in (".target.gz", ".target"):
        cand = os.path.join(TROOT, sub, name + ext)
        if os.path.exists(cand):
            path = cand
    if path:
        TargetService.load_target(body, path, weight=float(w))
        log("target", rel, w)
    else:
        log("target MISSING (skipped)", rel)
TargetService.bake_targets(body)
arm = HumanService.add_builtin_rig(body, "default")
log("MPFB human + default rig:", len(body.data.vertices), "verts,", len(arm.data.bones), "bones")


def sel_only(o):
    bpy.ops.object.mode_set(mode="OBJECT") if bpy.context.object and bpy.context.object.mode != "OBJECT" else None
    for x in bpy.context.view_layer.objects:
        x.select_set(False)
    o.select_set(True)
    bpy.context.view_layer.objects.active = o


# ---- delete MPFB helper geometry (eyes/teeth/tights helpers, joint cubes)
sel_only(body)
for m in list(body.modifiers):
    if m.type == "MASK":
        body.modifiers.remove(m)
bm = bmesh.new()
bm.from_mesh(body.data)
dl = bm.verts.layers.deform.active
kill_groups = {body.vertex_groups[n].index for n in ("HelperGeometry", "JointCubes") if n in body.vertex_groups}
kill = [v for v in bm.verts if any(g in kill_groups and w > 0.0 for g, w in v[dl].items())]
bmesh.ops.delete(bm, geom=kill, context="VERTS")
bm.to_mesh(body.data)
bm.free()
for g in list(body.vertex_groups):
    if g.name.startswith(("helper-", "joint-")) or g.name in ("HelperGeometry", "JointCubes"):
        body.vertex_groups.remove(g)
log("helpers removed ->", len(body.data.vertices), "verts")

# ---- merge facial deform bones into 'head' (the face is drawn 2D)
FACE_KEEP = {"head"}
head_b = arm.data.bones["head"]
face_bones = [b.name for b in head_b.children_recursive]
hv = body.vertex_groups.get("head") or body.vertex_groups.new(name="head")
acc = np.zeros(len(body.data.vertices))
for v in body.data.vertices:
    for g in v.groups:
        gn = body.vertex_groups[g.group].name
        if gn in face_bones or gn == "head":
            acc[v.index] += g.weight
for i, w in enumerate(acc):
    if w > 0:
        hv.add([i], min(1.0, float(w)), "REPLACE")
for n in face_bones:
    g = body.vertex_groups.get(n)
    if g:
        body.vertex_groups.remove(g)
sel_only(arm)
bpy.ops.object.mode_set(mode="EDIT")
for n in face_bones:
    eb = arm.data.edit_bones.get(n)
    if eb:
        arm.data.edit_bones.remove(eb)
bpy.ops.object.mode_set(mode="OBJECT")
log("facial bones merged into head:", len(face_bones))

# ---- A-pose arms (turnaround settei stance, ~45 deg down), apply as rest
LEG_SPREAD_DEG = 0.0   # tried -3 (wider): the FR silhouette check showed the settei stance is NOT wider, the thighs are fuller
for pb in arm.pose.bones:
    pb.rotation_mode = "QUATERNION"
for side, sgn in (("L", 1.0), ("R", -1.0)):
    pb = arm.pose.bones["upperarm01." + side]
    v_rest = (pb.bone.tail_local - pb.bone.head_local).normalized()
    v_tgt = Vector((sgn * 0.70, 0.05, -0.71)).normalized()     # measured on the FR settei cut (shoulder -> fingertip)
    q = v_rest.rotation_difference(v_tgt)
    qr = pb.bone.matrix_local.to_quaternion()
    pb.rotation_quaternion = qr.inverted() @ q @ qr
    # settei stance: feet a little wider than the MPFB default (FR silhouette check)
    pl = arm.pose.bones["upperleg01." + side]
    vl = (pl.bone.tail_local - pl.bone.head_local).normalized()
    ql = vl.rotation_difference(Quaternion((0, 1, 0), sgn * math.radians(LEG_SPREAD_DEG)) @ vl)
    qrl = pl.bone.matrix_local.to_quaternion()
    pl.rotation_quaternion = qrl.inverted() @ ql @ qrl
bpy.context.view_layer.update()
RigService.apply_pose_as_rest_pose(arm)
log("A-pose applied as rest")


# ------------------------------------------------------------------ anime head
def vco(o):
    a = np.empty(len(o.data.vertices) * 3)
    o.data.vertices.foreach_get("co", a)
    return a.reshape(-1, 3)


def set_vco(o, a):
    o.data.vertices.foreach_set("co", a.ravel())
    o.data.update()


def group_weights(o, name):
    w = np.zeros(len(o.data.vertices))
    g = o.vertex_groups.get(name)
    if g is None:
        return w
    for v in o.data.vertices:
        for gg in v.groups:
            if gg.group == g.index:
                w[v.index] = gg.weight
    return w


def neighbours(o):
    me = o.data
    e = np.empty(len(me.edges) * 2, dtype=np.int64)
    me.edges.foreach_get("vertices", e)
    e = e.reshape(-1, 2)
    nb = [[] for _ in range(len(me.vertices))]
    for a, b in e:
        nb[a].append(b)
        nb[b].append(a)
    return nb


V = vco(body)
W_HEAD = group_weights(body, "head")
# -- close the face: delete mouth-cavity / inner-lid geometry hidden behind the
#    face (ray toward the viewer hits the mesh), then fill the eye/mouth holes.
from mathutils.bvhtree import BVHTree  # noqa: E402
_bm = bmesh.new()
_bm.from_mesh(body.data)
_bm.verts.ensure_lookup_table()
_tree = BVHTree.FromBMesh(_bm)
_hc = V[W_HEAD > 0.98].mean(axis=0)
_inner = []
for v in _bm.verts:
    if W_HEAD[v.index] < 0.9 or v.co.y > _hc[1] or abs(v.co.x - _hc[0]) > 0.07:
        continue
    hit = _tree.ray_cast(v.co + Vector((0, -0.0008, 0)), Vector((0, -1, 0)), 0.2)
    if hit[0] is not None:
        _inner.append(v)
bmesh.ops.delete(_bm, geom=_inner, context="VERTS")
_bnd = [e for e in _bm.edges if e.is_boundary]
_filled = bmesh.ops.holes_fill(_bm, edges=_bnd, sides=0)
bmesh.ops.triangulate(_bm, faces=_filled["faces"]) if _filled["faces"] else None
_bm.to_mesh(body.data)
_bm.free()
log("face closed: removed", len(_inner), "hidden cavity verts; filled", len(_filled["faces"]), "hole faces")
V = vco(body)
W_HEAD = group_weights(body, "head")
NB = neighbours(body)
hb = arm.data.bones["head"]
NECK_PIVOT = np.array(hb.head_local)
hmask = W_HEAD > 0.98
HC = V[hmask].mean(axis=0)
zmin, zmax = V[hmask, 2].min(), V[hmask, 2].max()
ymin = V[hmask, 1].min()          # face front (character faces -Y)
log("head: centre", HC.round(3), "z", round(zmin, 3), round(zmax, 3), "front y", round(ymin, 3))

# face region = front of the head below the brow, above the chin
H = zmax - zmin
rel_z = (V[:, 2] - zmin) / H
front = (V[:, 1] < HC[1] - 0.02) & hmask & (np.abs(V[:, 0] - HC[0]) < 0.075) & (rel_z > 0.02) & (rel_z < 0.80)
idx = np.where(front)[0]
pin = ~front
S = V.copy()
_mx = max(len(NB[i]) for i in idx)
_nbi = np.array([NB[i] + [NB[i][0]] * (_mx - len(NB[i])) for i in idx])
_nbw = np.array([[1.0] * len(NB[i]) + [0.0] * (_mx - len(NB[i])) for i in idx])
_nbw /= _nbw.sum(axis=1, keepdims=True)
for it in range(600):  # Laplacian smoothing of the face front: removes nose/lip/socket relief
    S[idx] = (S[_nbi] * _nbw[:, :, None]).sum(axis=1)
# keep a small nose bump + slight lip volume (anime: tiny nose point)
keep = np.zeros(len(V))
nose_c = np.array([HC[0], ymin, zmin + 0.40 * H])
dn = np.linalg.norm((V - nose_c) * np.array([1.0, 0.6, 0.8]), axis=1)
keep = np.clip(1.0 - dn / 0.022, 0, 1) * 0.35
V2 = S + (V - S) * keep[:, None]
# anime proportion: slightly narrower, softer lower face (soft oval, full cheeks per face spec)
low = np.clip((0.42 - rel_z) / 0.42, 0, 1) * hmask
V2[:, 0] = HC[0] + (V2[:, 0] - HC[0]) * (1.0 - 0.06 * low)
# scale the head about the neck pivot (anime head:body ratio), blended by head weight
s = P["head_scale"]
wb = np.clip(W_HEAD, 0, 1)[:, None]
V2 = NECK_PIVOT + (V2 - NECK_PIVOT) * (1.0 + (s - 1.0) * wb)
set_vco(body, V2)
# move head bone tail / child positions accordingly (scale about pivot)
sel_only(arm)
bpy.ops.object.mode_set(mode="EDIT")
eb = arm.data.edit_bones["head"]
eb.tail = Vector(NECK_PIVOT) + (eb.tail - Vector(NECK_PIVOT)) * s
bpy.ops.object.mode_set(mode="OBJECT")
V = vco(body)
HC = NECK_PIVOT + (HC - NECK_PIVOT) * s
zmin = NECK_PIVOT[2] + (zmin - NECK_PIVOT[2]) * s
zmax = NECK_PIVOT[2] + (zmax - NECK_PIVOT[2]) * s
H = zmax - zmin
ymin = V[hmask, 1].min()
log("anime head pass: smoothed", len(idx), "face verts; scale", s)

# ------------------------------------------------------------------ face mapping ("FaceKit" UV)
# The 3D face is mapped onto the owner's 250x370 kit head crop: kit px
# (125, 22) = crown centre, y 268 = chin, cheek-to-cheek at eye level = 174 px.
fc = (np.abs(V[:, 0] - HC[0]) < 0.012) & (V[:, 1] < HC[1]) & hmask
Z_CHIN = V[fc, 2].min()
Z_CROWN = zmax
K_CROWN, K_CHIN, K_EYE = 22.0, 268.0, 152.0
z_eye = Z_CROWN - (K_EYE - K_CROWN) / (K_CHIN - K_CROWN) * (Z_CROWN - Z_CHIN)
band = hmask & (np.abs(V[:, 2] - z_eye) < 0.008) & (V[:, 1] < HC[1] - 0.02)
HW = V[band, 0].max() - V[band, 0].min()
log("face map: chin z %.3f crown z %.3f eye z %.3f cheek width %.3f" % (Z_CHIN, Z_CROWN, z_eye, HW))
KX = 125.0 + (V[:, 0] - HC[0]) / HW * 174.0
KY = K_CROWN + (Z_CROWN - V[:, 2]) / (Z_CROWN - Z_CHIN) * (K_CHIN - K_CROWN)
me = body.data
uvl = me.uv_layers.new(name="FaceKit")
loop_v = np.empty(len(me.loops), dtype=np.int64)
me.loops.foreach_get("vertex_index", loop_v)
uv = np.stack([KX[loop_v] / 250.0, 1.0 - KY[loop_v] / 370.0], 1)
uvl.data.foreach_set("uv", uv.ravel())
if me.uv_layers[0].name != "FaceKit":
    me.uv_layers.active_index = 0
# face mask: front half of the head only (decals never print on the back of the head)
fm = np.clip((HC[1] - 0.005 - V[:, 1]) / 0.02, 0, 1) * np.clip((W_HEAD - 0.6) / 0.35, 0, 1)
fm *= (KY < 300).astype(float)
attr = me.color_attributes.new(name="face_mask", type="FLOAT_COLOR", domain="POINT")
attr.data.foreach_set("color", np.repeat(fm, 4).astype(np.float32))
# Xrd-style shade bias (0.5 = neutral, lower = shades sooner): under-chin / neck
# and the inner-thigh / under-bust creases are biased toward shadow.
bias = np.full(len(V), 0.5)
neck_zone = (V[:, 2] < Z_CHIN + 0.005) & (V[:, 2] > Z_CHIN - 0.07) & (np.abs(V[:, 0]) < 0.07)
bias[neck_zone] -= 0.35 * np.clip((Z_CHIN + 0.005 - V[neck_zone, 2]) / 0.03, 0, 1) * np.clip((V[neck_zone, 2] - (Z_CHIN - 0.07)) / 0.03, 0, 1)
battr = me.color_attributes.new(name="shade_bias", type="FLOAT_COLOR", domain="POINT")
battr.data.foreach_set("color", np.repeat(np.clip(bias, 0, 1), 4).astype(np.float32))
FACE = dict(z_chin=float(Z_CHIN), z_crown=float(Z_CROWN), z_eye=float(z_eye), hw=float(HW), hc=[float(x) for x in HC])


def kit_to_world(kx, ky, push=0.0):
    """kit px -> 3D point on the face surface (nearest front vertex), for accessories"""
    x = HC[0] + (kx - 125.0) / 174.0 * HW
    z = Z_CROWN - (ky - K_CROWN) / (K_CHIN - K_CROWN) * (Z_CROWN - Z_CHIN)
    m = hmask & (V[:, 1] < HC[1])
    d = (V[m, 0] - x) ** 2 + (V[m, 2] - z) ** 2
    y = V[m][np.argmin(d), 1]
    return Vector((x, y - push, z))


# ------------------------------------------------------------------ armature: controls, IK/FK
arm.name = "TAMMY_rig"
arm.data.name = "TAMMY_rig_data"
body.name = "TAMMY_body"
sel_only(arm)
bpy.ops.object.mode_set(mode="EDIT")
E = arm.data.edit_bones
mpfb_root = E["root"]
master = E.new("CTRL_master")
master.head, master.tail = Vector((0, 0, 0)), Vector((0, 0.35, 0))
mpfb_root.parent = master
head_e = E["head"]
hhead = Vector(head_e.head)
face_ctrl = E.new("CTRL_face")
face_ctrl.head = Vector((HC[0], ymin - 0.10, FACE["z_eye"]))
face_ctrl.tail = face_ctrl.head + Vector((0, 0, 0.04))
face_ctrl.parent = head_e
look = E.new("CTRL_eye_look")
look.head = face_ctrl.head + Vector((0, -0.02, 0))
look.tail = look.head + Vector((0, 0, 0.02))
look.parent = face_ctrl
brow = E.new("CTRL_brow")
brow.head = face_ctrl.head + Vector((0, -0.02, 0.035))
brow.tail = brow.head + Vector((0, 0, 0.015))
brow.parent = face_ctrl
fwd = E.new("MCH_head_fwd")
fwd.head = Vector((HC[0], HC[1], HC[2]))
fwd.tail = fwd.head + Vector((0, -0.1, 0))
fwd.parent = head_e
aim = E.new("CTRL_view_aim")
aim.head = Vector(fwd.head)
aim.tail = aim.head + Vector((0, -0.1, 0))
aim.parent = master
IKB = {}
for side, sg in (("L", 1), ("R", -1)):
    w = E["wrist." + side]
    t = E.new("IK_hand." + side)
    t.head, t.tail, t.roll = Vector(w.head), Vector(w.tail), w.roll     # same frame as the wrist: Copy Rotation is a no-op at rest
    t.parent = master
    el = E["lowerarm01." + side]
    pe = E.new("POLE_elbow." + side)
    pe.head = Vector(el.head) + Vector((0, 0.35, 0))
    pe.tail = pe.head + Vector((0, 0.05, 0))
    pe.parent = master
    f = E["foot." + side]
    tf = E.new("IK_foot." + side)
    tf.head, tf.tail, tf.roll = Vector(f.head), Vector(f.tail), f.roll
    tf.parent = master
    kn = E["lowerleg01." + side]
    pk = E.new("POLE_knee." + side)
    pk.head = Vector(kn.head) + Vector((0, -0.45, 0))
    pk.tail = pk.head + Vector((0, -0.05, 0))
    pk.parent = master
    IKB[side] = dict(hand=t.name, elbow=pe.name, foot=tf.name, knee=pk.name)
for n in [b.name for b in E]:
    pass
ctrl_names = ["CTRL_master", "CTRL_face", "CTRL_eye_look", "CTRL_brow", "CTRL_view_aim"] + [v for d in IKB.values() for v in d.values()]
for n in ctrl_names + ["MCH_head_fwd"]:
    E[n].use_deform = False
bpy.ops.object.mode_set(mode="POSE")
PB = arm.pose.bones
mst = PB["CTRL_master"]
props = {
    "mouth": (0, 0, len(ATLAS["mouths"]["states"]) - 1, "MOUTH: " + " ".join("%d=%s" % (i, s) for i, s in enumerate(ATLAS["mouths"]["states"]))),
    "eyes": (0, 0, len(ATLAS["eyes"]["states"]) - 1, "EYES: " + " ".join("%d=%s" % (i, s) for i, s in enumerate(ATLAS["eyes"]["states"]))),
    "brows": (0, 0, len(ATLAS["brows"]["states"]) - 1, "BROWS: " + " ".join("%d=%s" % (i, s) for i, s in enumerate(ATLAS["brows"]["states"]))),
}
fpb = PB["CTRL_face"]
for k, (dv, lo, hi, desc) in props.items():
    fpb[k] = dv
    ui = fpb.id_properties_ui(k)
    ui.update(min=lo, max=hi, soft_min=lo, soft_max=hi, description=desc)
for k, dv, lo, hi, desc in (
        ("ik_arm_L", 0.0, 0.0, 1.0, "0 = FK arm, 1 = IK arm (IK_hand.L + POLE_elbow.L)"),
        ("ik_arm_R", 0.0, 0.0, 1.0, "0 = FK arm, 1 = IK arm (IK_hand.R + POLE_elbow.R)"),
        ("ik_leg_L", 1.0, 0.0, 1.0, "0 = FK leg, 1 = IK leg (IK_foot.L + POLE_knee.L)"),
        ("ik_leg_R", 1.0, 0.0, 1.0, "0 = FK leg, 1 = IK leg (IK_foot.R + POLE_knee.R)"),
        ("light_az", 35.0, -180.0, 180.0, "toon key-light azimuth, degrees (0 = from camera-front, + = from her left / screen right)"),
        ("light_el", 35.0, -89.0, 89.0, "toon key-light elevation, degrees"),
        ("shadow_threshold", 0.12, -1.0, 1.0, "N.L cut between lit and shadow (higher = more shadow)"),
        ("face_shadow", 0.55, 0.0, 1.0, "how much the 2-tone shadow shows on the face (anime keeps faces cleaner)"),
        ("outline_px", 1.0, 0.0, 3.0, "inverted-hull outline width multiplier"),
        ("view_fix", 1.0, 0.0, 1.0, "angle-correct silhouette cheats (hair/nose shape keys driven by CTRL_view_aim)"),
        ("earrings", 1, 0, 1, "V4-sheet ear studs + cross dangle on her right ear (accessory piece; hoops never)")):
    mst[k] = dv
    ui = mst.id_properties_ui(k)
    ui.update(min=lo, max=hi, soft_min=lo, soft_max=hi, description=desc)
# eye look / brow limits (local X = screen horizontal, local Y(bone) = up)
for n, lim in (("CTRL_eye_look", 0.012), ("CTRL_brow", 0.006)):
    c = PB[n].constraints.new("LIMIT_LOCATION")
    for ax in ("x", "y", "z"):
        setattr(c, "use_min_" + ax, True)
        setattr(c, "use_max_" + ax, True)
        setattr(c, "min_" + ax, -lim if ax in ("x", "y") or n == "CTRL_eye_look" else 0)
        setattr(c, "max_" + ax, lim if ax in ("x", "y") or n == "CTRL_eye_look" else 0)
    c.owner_space = "LOCAL"
    c.use_transform_limit = True
PB["CTRL_view_aim"].constraints.new("DAMPED_TRACK").track_axis = "TRACK_Y"   # shot sets target = its camera


def drv(target_id_owner, path, index, expr, vars_):
    fc = target_id_owner.driver_add(path, index) if index is not None else target_id_owner.driver_add(path)
    d = fc.driver
    d.type = "SCRIPTED"
    d.expression = expr
    for name, kind, spec in vars_:
        v = d.variables.new()
        v.name = name
        v.type = kind
        if kind == "SINGLE_PROP":
            v.targets[0].id_type = "OBJECT"
            v.targets[0].id = arm
            v.targets[0].data_path = spec
        elif kind == "TRANSFORMS":
            v.targets[0].id = arm
            v.targets[0].bone_target = spec[0]
            v.targets[0].transform_type = spec[1]
            v.targets[0].transform_space = "LOCAL_SPACE"
        elif kind == "ROTATION_DIFF":
            v.targets[0].id = arm
            v.targets[0].bone_target = spec[0]
            v.targets[1].id = arm
            v.targets[1].bone_target = spec[1]
    return fc


# IK constraints (chains match MPFB's split bones: upperarm01/02 + lowerarm01/02)
def add_ik(bone, target, pole, chain, prop):
    c = PB[bone].constraints.new("IK")
    c.target = arm
    c.subtarget = target
    c.pole_target = arm
    c.pole_subtarget = pole
    c.chain_count = chain
    c.use_tail = True
    c.use_stretch = False
    c.influence = 0.0
    IKPROP[c.name + bone] = prop
    c.name = "IK_" + prop
    return c


IKC = []
IKPROP = {}
for side in ("L", "R"):
    IKC.append(add_ik("lowerarm02." + side, IKB[side]["hand"], IKB[side]["elbow"], 4, "ik_arm_" + side))
    IKC.append(add_ik("lowerleg02." + side, IKB[side]["foot"], IKB[side]["knee"], 4, "ik_leg_" + side))
    cr = PB["wrist." + side].constraints.new("COPY_ROTATION")
    cr.target, cr.subtarget = arm, IKB[side]["hand"]
    drv(cr, "influence", None, "v", [("v", "SINGLE_PROP", 'pose.bones["CTRL_master"]["ik_arm_%s"]' % side)])
    cr2 = PB["foot." + side].constraints.new("COPY_ROTATION")
    cr2.target, cr2.subtarget = arm, IKB[side]["foot"]
    drv(cr2, "influence", None, "v", [("v", "SINGLE_PROP", 'pose.bones["CTRL_master"]["ik_leg_%s"]' % side)])
bpy.ops.object.mode_set(mode="OBJECT")


def bone_pos_snapshot():
    bpy.context.view_layer.update()
    return {b.name: (arm.matrix_world @ b.tail).copy() for b in arm.pose.bones if b.name.startswith(("lowerarm", "upperarm", "lowerleg", "upperleg"))}


# pick each IK pole angle so IK-at-rest == rest pose (measured, not guessed):
# drivers are added only AFTER the search, so the influence we set is the one evaluated
ref = bone_pos_snapshot()
for c in IKC:
    side = c.subtarget[-1]
    names_ = [n for n in ref if n.endswith("." + side) and (("arm" in n) == ("hand" in c.subtarget))]
    c.influence = 1.0
    best = None
    for ang in range(-180, 180, 3):
        c.pole_angle = math.radians(ang)
        snap = bone_pos_snapshot()
        err = max((snap[n] - ref[n]).length for n in names_)
        if best is None or err < best[0]:
            best = (err, ang)
    c.pole_angle = math.radians(best[1])
    c.influence = 0.0
    log("IK", c.subtarget, "pole angle", best[1], "max rest error %.4f m" % best[0])
for c in IKC:
    drv(c, "influence", None, "v", [("v", "SINGLE_PROP", 'pose.bones["CTRL_master"]["%s"]' % c.name[3:])])
for side in ("L", "R"):
    mst["ik_leg_" + side] = 1.0


# ------------------------------------------------------------------ toon shading
TEX = os.path.join(RIGDIR, "textures")


def img(name):
    path = os.path.join(TEX, name)
    im = bpy.data.images.load(path, check_existing=True)
    im.colorspace_settings.name = "sRGB"
    im.alpha_mode = "STRAIGHT"
    return im


class NT:
    """tiny node-tree helper"""

    def __init__(self, mat):
        mat.use_nodes = True
        self.t = mat.node_tree
        self.t.nodes.clear()
        self.x = 0

    def n(self, kind, **kw):
        nd = self.t.nodes.new(kind)
        nd.location = (self.x, 0)
        self.x += 40
        for k, v in kw.items():
            if k.startswith("in_"):
                key = k[3:]
                key = int(key) if key.isdigit() else key
                nd.inputs[key].default_value = v
            else:
                setattr(nd, k, v)
        return nd

    def l(self, a, b):
        self.t.links.new(a, b)

    def math(self, op, a, b=None, clamp=False):
        m = self.n("ShaderNodeMath", operation=op, use_clamp=clamp)
        for i, v in enumerate((a, b)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                m.inputs[i].default_value = v
            else:
                self.l(v, m.inputs[i])
        return m.outputs[0]

    def value(self, v=0.0):
        nd = self.n("ShaderNodeValue")
        nd.outputs[0].default_value = v
        return nd

    def mix(self, fac, a, b):
        m = self.n("ShaderNodeMix", data_type="RGBA", blend_type="MIX")
        for sock, v in ((m.inputs[0], fac), (m.inputs[6], a), (m.inputs[7], b)):
            if isinstance(v, (tuple, list)):
                sock.default_value = tuple(v) + ((1.0,) if len(v) == 3 else ())
            elif isinstance(v, (int, float)):
                sock.default_value = v
            else:
                self.l(v, sock)
        return m.outputs[2]

    def rgb(self, c):
        nd = self.n("ShaderNodeRGB")
        nd.outputs[0].default_value = tuple(lin(c)) + (1.0,)
        return nd.outputs[0]


def prop_value(nt, prop, bone="CTRL_master", default=0.0):
    nd = nt.value(default)
    drv(nd.outputs[0], "default_value", None, "v", [("v", "SINGLE_PROP", 'pose.bones["%s"]["%s"]' % (bone, prop))])
    return nd.outputs[0]


def toon_lambert(nt):
    """N.L against the rig's art-directed key light (world space) -> -1..1"""
    az = nt.math("RADIANS", prop_value(nt, "light_az", default=35.0))
    el = nt.math("RADIANS", prop_value(nt, "light_el", default=35.0))
    ce = nt.math("COSINE", el)
    lx = nt.math("MULTIPLY", ce, nt.math("SINE", az))
    ly = nt.math("MULTIPLY", nt.math("MULTIPLY", ce, nt.math("COSINE", az)), -1.0)
    lz = nt.math("SINE", el)
    cmb = nt.n("ShaderNodeCombineXYZ")
    nt.l(lx, cmb.inputs[0]); nt.l(ly, cmb.inputs[1]); nt.l(lz, cmb.inputs[2])
    geo = nt.n("ShaderNodeNewGeometry")
    dot = nt.n("ShaderNodeVectorMath", operation="DOT_PRODUCT")
    nt.l(geo.outputs["Normal"], dot.inputs[0])
    nt.l(cmb.outputs[0], dot.inputs[1])
    return dot.outputs["Value"]


def toon_material(name, lit, shadow, deep=None, bias_attr=None, face=False):
    mat = bpy.data.materials.new(name)
    nt = NT(mat)
    ndl = toon_lambert(nt)
    if bias_attr:
        at = nt.n("ShaderNodeAttribute", attribute_name=bias_attr, attribute_type="GEOMETRY")
        b = nt.math("MULTIPLY", nt.math("SUBTRACT", at.outputs["Fac"], 0.5), 2.0)
        ndl = nt.math("ADD", ndl, b)
    thr = prop_value(nt, "shadow_threshold", default=0.12)
    lit_f = nt.math("GREATER_THAN", ndl, thr)              # constant ramp, step 1 (2-tone)
    col = nt.mix(lit_f, nt.rgb(shadow), nt.rgb(lit))
    if deep:
        deep_f = nt.math("LESS_THAN", ndl, nt.math("SUBTRACT", thr, 0.55))  # step 2 (3-tone core shadow)
        col = nt.mix(deep_f, col, nt.rgb(deep))
    if face:
        fm = nt.n("ShaderNodeAttribute", attribute_name="face_mask", attribute_type="GEOMETRY").outputs["Fac"]
        keep = nt.math("MULTIPLY", fm, nt.math("SUBTRACT", 1.0, prop_value(nt, "face_shadow", default=0.55)))
        col = nt.mix(nt.math("MULTIPLY", keep, nt.math("SUBTRACT", 1.0, lit_f)), col, nt.rgb(lit))
        col = face_decals(nt, col, fm)
    em = nt.n("ShaderNodeEmission")
    nt.l(col, em.inputs["Color"])
    out = nt.n("ShaderNodeOutputMaterial")
    nt.l(em.outputs[0], out.inputs["Surface"])
    return mat


# ---- 2D face features: UV-offset sprite-sheet decals on the FaceKit UV
def face_decals(nt, col, fmask):
    uvn = nt.n("ShaderNodeUVMap", uv_map="FaceKit")
    sep = nt.n("ShaderNodeSeparateXYZ")
    nt.l(uvn.outputs[0], sep.inputs[0])
    KXs = nt.math("MULTIPLY", sep.outputs[0], 250.0)
    KYs = nt.math("MULTIPLY", nt.math("SUBTRACT", 1.0, sep.outputs[1]), 370.0)
    T = ATLAS["texels_per_px"]

    def decal(image, cx, cy, cw, ch, idx=None, cols=1, rows=1, mirror=False, scale=None):
        # local cell coords
        lx = nt.math("ADD", nt.math("DIVIDE", nt.math("SUBTRACT", KXs, cx), cw), 0.5)
        ly = nt.math("ADD", nt.math("DIVIDE", nt.math("SUBTRACT", KYs, cy), ch), 0.5)
        if scale is not None:
            lx = nt.math("ADD", nt.math("DIVIDE", nt.math("SUBTRACT", lx, 0.5), scale), 0.5)
            ly = nt.math("ADD", nt.math("DIVIDE", nt.math("SUBTRACT", ly, 0.5), scale), 0.5)
        if mirror:
            lx = nt.math("SUBTRACT", 1.0, lx)
        inside = nt.math("MULTIPLY",
                         nt.math("MULTIPLY", nt.math("GREATER_THAN", lx, 0.0), nt.math("LESS_THAN", lx, 1.0)),
                         nt.math("MULTIPLY", nt.math("GREATER_THAN", ly, 0.0), nt.math("LESS_THAN", ly, 1.0)))
        if idx is None:
            u, v = lx, nt.math("SUBTRACT", 1.0, ly)
        else:
            colf = nt.math("FLOORED_MODULO", idx, cols)
            rowf = nt.math("FLOOR", nt.math("DIVIDE", nt.math("ADD", idx, 0.01), cols))
            u = nt.math("DIVIDE", nt.math("ADD", colf, lx), cols)
            v = nt.math("SUBTRACT", 1.0, nt.math("DIVIDE", nt.math("ADD", rowf, ly), rows))
        cmb = nt.n("ShaderNodeCombineXYZ")
        nt.l(u, cmb.inputs[0]); nt.l(v, cmb.inputs[1])
        tx = nt.n("ShaderNodeTexImage", image=img(image), extension="CLIP", interpolation="Linear")
        nt.l(cmb.outputs[0], tx.inputs[0])
        a = nt.math("MULTIPLY", nt.math("MULTIPLY", tx.outputs["Alpha"], inside), fmask)
        return tx.outputs["Color"], a

    def over(base, c, a):
        return nt.mix(a, base, c)

    # blush / cross tattoo / face gems (full kit box)
    c, a = decal("marks.png", 125, 185, 250, 370)
    col = over(col, c, a)
    c, a = decal("nose.png", 125, 193, 54, 42)
    col = over(col, c, a)
    M = ATLAS["mouths"]
    mi = prop_value(nt, "mouth", "CTRL_face")
    c, a = decal("mouths.png", M["centre"][0], M["centre"][1], M["cell_px"][0], M["cell_px"][1], mi, M["cols"], M["rows"])
    col = over(col, c, a)
    EY = ATLAS["eyes"]
    ei = prop_value(nt, "eyes", "CTRL_face")
    wink = len(EY["states"]) - 1
    is_wink = nt.math("COMPARE", ei, float(wink))
    ei_screen_left = nt.math("MULTIPLY", ei, nt.math("SUBTRACT", 1.0, is_wink))   # her right eye stays OPEN in WINK
    surprised = nt.math("COMPARE", ei, float(EY["states"].index("SURPRISED")))
    iris_scale = nt.math("SUBTRACT", 1.0, nt.math("MULTIPLY", surprised, 0.22))
    look_x = nt.n("ShaderNodeValue")
    drv(look_x.outputs[0], "default_value", None, "v*%f" % (10.0 / 0.012), [("v", "TRANSFORMS", ("CTRL_eye_look", "LOC_X"))])
    look_y = nt.n("ShaderNodeValue")
    drv(look_y.outputs[0], "default_value", None, "-v*%f" % (6.0 / 0.012), [("v", "TRANSFORMS", ("CTRL_eye_look", "LOC_Y"))])
    IR = EY["iris"]
    white_c = nt.rgb((0.97, 0.95, 0.93))
    iris_cell = EY["iris_cell_px"]
    for key, mirror, idx in (("centre_R_screen_left", False, ei_screen_left), ("centre_L_screen_right", True, ei)):
        ex, ey = EY[key]
        _, wa = decal("eye_white.png", ex, ey, EY["cell_px"][0], EY["cell_px"][1], idx, EY["cols"], EY["rows"], mirror)
        col = over(col, white_c, wa)
        offx = IR["centre_offset_px"][0] * (-1 if mirror else 1)
        icx = nt.math("ADD", look_x.outputs[0], ex + offx)
        icy = nt.math("ADD", look_y.outputs[0], ey + IR["centre_offset_px"][1])
        ic, ia = decal("iris.png", icx, icy, iris_cell, iris_cell, None, 1, 1, False, iris_scale)
        col = over(col, ic, nt.math("MULTIPLY", ia, wa))
        lc, la = decal("eye_line.png", ex, ey, EY["cell_px"][0], EY["cell_px"][1], idx, EY["cols"], EY["rows"], mirror)
        col = over(col, lc, la)
    BR = ATLAS["brows"]
    bi = prop_value(nt, "brows", "CTRL_face")
    by = nt.n("ShaderNodeValue")
    drv(by.outputs[0], "default_value", None, "-v*%f" % (8.0 / 0.006), [("v", "TRANSFORMS", ("CTRL_brow", "LOC_Y"))])
    for key, mirror in (("centre_R_screen_left", False), ("centre_L_screen_right", True)):
        bx, byy = BR[key]
        c, a = decal("brows.png", bx, nt.math("ADD", by.outputs[0], byy), BR["cell_px"][0], BR["cell_px"][1], bi, BR["cols"], BR["rows"], mirror)
        col = over(col, c, a)
    return col


def outline_material(name):
    mat = bpy.data.materials.new(name)
    nt = NT(mat)
    geo = nt.n("ShaderNodeNewGeometry")
    em = nt.n("ShaderNodeEmission")
    em.inputs["Color"].default_value = tuple(lin(COL["outline"])) + (1,)
    tr = nt.n("ShaderNodeBsdfTransparent")
    mx = nt.n("ShaderNodeMixShader")
    nt.l(geo.outputs["Backfacing"], mx.inputs[0])       # front faces of the hull = transparent
    nt.l(tr.outputs[0], mx.inputs[1])
    nt.l(em.outputs[0], mx.inputs[2])
    out = nt.n("ShaderNodeOutputMaterial")
    nt.l(mx.outputs[0], out.inputs["Surface"])
    mat.use_backface_culling = True
    try:
        mat.surface_render_method = "DITHERED"
    except Exception:
        pass
    return mat


MAT_OUT = outline_material("TAMMY_outline")
MAT_SKIN = toon_material("TAMMY_skin", COL["skin_lit"], COL["skin_shadow"], COL["skin_deep"], "shade_bias", face=True)
body.data.materials.clear()
body.data.materials.append(MAT_SKIN)
body.data.materials.append(MAT_OUT)
for p_ in body.data.polygons:
    p_.material_index = 0
log("toon skin + 2D face decals wired")


def add_outline(o, thickness, slot_index=None):
    if slot_index is None:
        o.data.materials.append(MAT_OUT)
        slot_index = len(o.data.materials) - 1
    m = o.modifiers.new("DG_outline_hull", "SOLIDIFY")
    m.thickness = -thickness
    m.offset = 1.0
    m.use_flip_normals = True
    m.use_rim = False
    m.material_offset = slot_index
    m.use_quality_normals = True
    drv(m, "thickness", None, "-%f*v" % thickness, [("v", "SINGLE_PROP", 'pose.bones["CTRL_master"]["outline_px"]')])
    return m


# ------------------------------------------------------------------ Xrd normal editing: proxy ellipsoid -> face/head normals
COLL = bpy.data.collections.new("TAMMY_RIG")
scene.collection.children.link(COLL)
WID = bpy.data.collections.new("TAMMY_widgets_hidden")
COLL.children.link(WID)
WID.hide_render = True
WID.hide_viewport = True


def to_coll(o, c=None):
    for u in list(o.users_collection):
        u.objects.unlink(o)
    (c or COLL).objects.link(o)


def parent_to_bone(o, bone):
    """bone-parent keeping the world transform"""
    mw = o.matrix_world.copy()
    o.parent = arm
    o.parent_type = "BONE"
    o.parent_bone = bone
    bpy.context.view_layer.update()
    o.matrix_world = mw


def proxy_ellipsoid(name, centre, radii, bone):
    bm_ = bmesh.new()
    bmesh.ops.create_uvsphere(bm_, u_segments=48, v_segments=32, radius=1.0)
    for v in bm_.verts:
        v.co = Vector((v.co.x * radii[0], v.co.y * radii[1], v.co.z * radii[2])) + centre
    me_ = bpy.data.meshes.new(name)
    bm_.to_mesh(me_)
    bm_.free()
    for p_ in me_.polygons:
        p_.use_smooth = True
    o = bpy.data.objects.new(name, me_)
    to_coll(o, WID)
    parent_to_bone(o, bone)
    return o


_hx = V[hmask & (np.abs(V[:, 2] - FACE["z_eye"]) < 0.03), 0]
_hy = V[hmask & (V[:, 2] > FACE["z_eye"] - 0.03), 1]
head_r = ((np.percentile(_hx, 99) - np.percentile(_hx, 1)) / 2 * 0.92, (_hy.max() - _hy.min()) / 2, (Z_CROWN - Z_CHIN) / 2)
HEAD_CENTRE = np.array((HC[0], (_hy.max() + _hy.min()) / 2, (Z_CROWN + Z_CHIN) / 2 - 0.004))
HEAD_PROXY = proxy_ellipsoid("TAMMY_head_normal_proxy", Vector(HEAD_CENTRE), head_r, "head")
nm_w = np.clip((W_HEAD - 0.55) / 0.4, 0, 1) * np.clip((V[:, 2] - (Z_CHIN - 0.01)) / 0.015, 0, 1)
gN = body.vertex_groups.new(name="DG_normal_from_proxy")
for i, w in enumerate(nm_w):
    if w > 0:
        gN.add([i], float(w), "REPLACE")
for p_ in body.data.polygons:
    p_.use_smooth = True
dt = body.modifiers.new("DG_face_normals_xrd", "DATA_TRANSFER")
dt.object = HEAD_PROXY
dt.use_loop_data = True
dt.data_types_loops = {"CUSTOM_NORMAL"}
dt.loop_mapping = "POLYINTERP_NEAREST"
dt.vertex_group = gN.name
dt.mix_mode = "REPLACE"
dt.mix_factor = 1.0
log("head normal proxy + data transfer")


# ------------------------------------------------------------------ geometry helpers
BODY_BVH = BVHTree.FromPolygons([tuple(v) for v in V], [tuple(p_.vertices) for p_ in body.data.polygons])


def surf_y(x, z, front=True, default=None):
    """body surface y at (x,z) seen from the front (-Y) or back (+Y)"""
    o = Vector((x, -2.0 if front else 2.0, z))
    d = Vector((0, 1.0 if front else -1.0, 0))
    hit = BODY_BVH.ray_cast(o, d, 4.0)
    return hit[0].y if hit[0] is not None else default


def catmull(pts, n):
    pts = [np.array(p, float) for p in pts]
    P_ = [pts[0] + (pts[0] - pts[1])] + pts + [pts[-1] + (pts[-1] - pts[-2])]
    out = []
    segs = len(pts) - 1
    for i in range(segs):
        p0, p1, p2, p3 = P_[i], P_[i + 1], P_[i + 2], P_[i + 3]
        for t in np.linspace(0, 1, n, endpoint=(i == segs - 1)):
            t2, t3 = t * t, t * t * t
            out.append(0.5 * ((2 * p1) + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t2 + (-p0 + 3 * p1 - 3 * p2 + p3) * t3))
    return np.array(out)


def strand_mesh(path, w0, w1, depth=0.38, axis_ref=None, seg=8, taper_pow=1.0, tip=True):
    """tube with flattened elliptic section along a path; width tapers w0 -> w1"""
    path = np.asarray(path)
    n = len(path)
    verts, faces = [], []
    ref = np.array(axis_ref) if axis_ref is not None else None
    for i in range(n):
        t = i / (n - 1)
        T = path[min(i + 1, n - 1)] - path[max(i - 1, 0)]
        T /= np.linalg.norm(T) + 1e-9
        if axis_ref is not None:
            out_dir = path[i] - ref                     # radial from the head centre
        else:
            out_dir = path[i] - np.array([0.0, HC[1], path[i][2]])   # radial from the body's vertical axis
        out_dir = out_dir - T * np.dot(out_dir, T)
        if np.linalg.norm(out_dir) < 1e-6:
            out_dir = np.array([0, -1.0, 0])
        out_dir /= np.linalg.norm(out_dir) + 1e-9
        S = np.cross(T, out_dir)
        S /= np.linalg.norm(S) + 1e-9
        w = w0 + (w1 - w0) * (t ** taper_pow)
        for k in range(seg):
            a = 2 * math.pi * k / seg
            verts.append(path[i] + S * math.cos(a) * w * 0.5 + out_dir * math.sin(a) * w * 0.5 * depth)
    for i in range(n - 1):
        for k in range(seg):
            a, b = i * seg + k, i * seg + (k + 1) % seg
            faces.append((a, b, b + seg, a + seg))
    faces.append(tuple(range(seg))[::-1])
    if tip:
        verts.append(path[-1] + (path[-1] - path[-2]) * 0.6)
        ti = len(verts) - 1
        base = (n - 1) * seg
        for k in range(seg):
            faces.append((base + k, base + (k + 1) % seg, ti))
    else:
        faces.append(tuple(range((n - 1) * seg, n * seg)))
    return verts, faces


class MeshAcc:
    def __init__(self):
        self.v, self.f, self.tag = [], [], []

    def add(self, verts, faces, tag=0.0):
        o = len(self.v)
        self.v += [tuple(x) for x in verts]
        self.f += [tuple(i + o for i in fc_) for fc_ in faces]
        self.tag += [tag] * len(verts)

    def obj(self, name):
        me_ = bpy.data.meshes.new(name)
        me_.from_pydata(self.v, [], self.f)
        me_.update()
        me_.validate()
        for p_ in me_.polygons:
            p_.use_smooth = True
        o = bpy.data.objects.new(name, me_)
        to_coll(o)
        return o


def bone_head(n):
    return np.array(arm.data.bones[n].head_local)


def bone_tail(n):
    return np.array(arm.data.bones[n].tail_local)


# ------------------------------------------------------------------ HAIR (royal blue, long + bangs) — V4 sheet
HCc = HEAD_CENTRE.copy()
HR = np.array(head_r)


def scalp(theta, phi, k=1.0):
    """point on the head ellipsoid; theta 0 = front (-Y), + toward her left (+X); phi elevation"""
    return HCc + np.array([math.sin(theta) * math.cos(phi) * HR[0], -math.cos(theta) * math.cos(phi) * HR[1], math.sin(phi) * HR[2]]) * k


Z_SH = float(bone_head("upperarm01.L")[2])               # shoulder joint height
Z_BUST = float(bone_head("breast.L")[2])
Z_WAIST = float(bone_head("spine03")[2])
Z_HIP = float(bone_head("upperleg01.L")[2])
SH_X = float(bone_head("upperarm01.L")[0])
z_brow = FACE["z_eye"] + 0.25 * (FACE["z_crown"] - FACE["z_eye"])
log("landmarks: shoulder z %.3f bust z %.3f waist z %.3f hip z %.3f shoulder x %.3f" % (Z_SH, Z_BUST, Z_WAIST, Z_HIP, SH_X))
hair = MeshAcc()
# cap: the real scalp, offset outward (never inside the skull), above a hairline
#      that runs at the brow under the bangs and at the nape behind
bmc = bmesh.new()
bmc.from_mesh(body.data)
bmc.verts.ensure_lookup_table()
VB0 = vco(body)


def _hairline(p):
    th = math.atan2(p[0] - HCc[0], -(p[1] - HCc[1]))
    front_w = (1 + math.cos(th)) / 2
    return (z_brow + 0.010) * front_w + (Z_CHIN - 0.012) * (1 - front_w)


keep_v = set(i for i in range(len(VB0)) if W_HEAD[i] > 0.85 and VB0[i, 2] > _hairline(VB0[i]))
kill_ = [v for v in bmc.verts if v.index not in keep_v]
bmesh.ops.delete(bmc, geom=kill_, context="VERTS")
bmc.normal_update()
for v in bmc.verts:
    rel_top = max(0.0, (v.co.z - FACE["z_eye"]) / (FACE["z_crown"] - FACE["z_eye"]))
    v.co = v.co + v.normal * (0.006 + 0.010 * rel_top)
for _ in range(3):
    bmesh.ops.smooth_vert(bmc, verts=bmc.verts, factor=0.5, use_axis_x=True, use_axis_y=True, use_axis_z=True)
cap_me = bpy.data.meshes.new("cap")
bmc.to_mesh(cap_me)
bmc.free()
hair.add([v.co[:] for v in cap_me.vertices], [tuple(p_.vertices) for p_ in cap_me.polygons], 1.0)
bpy.data.meshes.remove(cap_me)
# bangs: 13 locks across the forehead, swept slightly to her left (screen right), tips at the brows/eyes
face_front_y = float(V[hmask & (np.abs(V[:, 0] - HC[0]) < 0.02), 1].min())
for i, th in enumerate(np.linspace(-1.15, 1.15, 13)):
    edge = abs(th) / 1.15
    root = scalp(th * 0.55, math.radians(62), 1.05)
    mid = scalp(th * 0.85, math.radians(30), 1.13)
    tip_z = z_brow - 0.012 - 0.02 * (1 - edge) * (0.6 + 0.4 * math.sin(i * 1.7) ** 2) + 0.045 * edge ** 2
    tip = scalp(th, math.asin(max(-0.9, min(0.9, (tip_z - HCc[2]) / (HR[2] * 1.1)))), 1.12)
    tip[0] += 0.012
    if abs(th) < 0.9:
        tip[1] = min(tip[1], face_front_y - 0.006)
    path = catmull([root, mid, tip], 7)
    vv, ff = strand_mesh(path, 0.034 - 0.006 * edge, 0.004, depth=0.45, axis_ref=HCc)
    hair.add(vv, ff, 2.0)
# side locks in front of the shoulders, down to the bust (V4: hair falls in front on both sides)
for side in (-1, 1):
    for j, (th, xo, zend, w) in enumerate(((1.30, 0.0, Z_BUST - 0.02, 0.05), (1.55, 0.03, Z_BUST + 0.03, 0.055), (1.78, 0.05, Z_BUST - 0.06, 0.05))):
        root = scalp(side * th * 0.8, math.radians(55), 1.05)
        p1 = scalp(side * th, math.radians(0), 1.16)
        x2 = side * (FACE["hw"] / 2 + 0.035 + xo * 0.4)
        p2 = np.array([x2, (surf_y(x2, Z_CHIN - 0.04, True, HC[1]) or HC[1]) - 0.03, Z_CHIN - 0.03])
        x3 = side * (SH_X * 0.75 + xo)
        y3 = surf_y(x3, Z_SH - 0.03, True, None)
        p3 = np.array([x3, (y3 if y3 is not None else HC[1] - 0.05) - 0.035, Z_SH - 0.03])
        x4 = side * (SH_X * 0.85 + xo)
        y4 = surf_y(x4, zend, True, None)
        p4 = np.array([x4, (y4 if y4 is not None else HC[1] - 0.12) - 0.03, zend])
        path = catmull([root, p1, p2, p3, p4], 8)
        vv, ff = strand_mesh(path, w * 0.7, 0.008, depth=0.42, axis_ref=None, taper_pow=2.0)
        hair.add(vv, ff, 3.0)
# back drape: 17 locks from ear to ear around the back, straight down to the hips
z_end_back = Z_HIP - 0.06
for i, th in enumerate(np.linspace(math.radians(100), math.radians(260), 17)):
    root = scalp(th, math.radians(45), 1.04)
    p1 = scalp(th, math.radians(-5), 1.14)
    sx = math.sin(th)
    pts = [root, p1]
    for zz, spread in ((Z_CHIN - 0.04, 0.85), (Z_SH, 1.0), (Z_BUST, 1.05), (Z_WAIST, 1.08), (z_end_back, 1.10)):
        x = sx * SH_X * 1.25 * spread
        yb = surf_y(x * 0.9, zz, False, None)
        if yb is None:
            yb = HC[1] + 0.06
        # side locks sit outside the arm line, centre locks on the back
        pts.append(np.array([x, max(yb + 0.03, HC[1] + 0.02) - (1 - abs(math.cos(th))) * 0.0, zz]))
    path = catmull(pts, 7)
    vv, ff = strand_mesh(path, 0.07, 0.016, depth=0.32, axis_ref=None, taper_pow=3.0)
    hair.add(vv, ff, 4.0)
HAIR = hair.obj("TAMMY_hair")
log("hair: %d verts (cap + 13 bangs + 6 front locks + 17 back locks)" % len(HAIR.data.vertices))


# ------------------------------------------------------------------ DRESS: black off-shoulder cable-knit sweater dress (V4)
names_torso = [g.name for g in body.vertex_groups if g.name.startswith(("spine", "pelvis", "breast", "upperleg", "root"))]
names_arm = [g.name for g in body.vertex_groups if g.name.startswith(("upperarm", "lowerarm", "wrist", "finger", "metacarpal", "shoulder", "clavicle"))]


def summed(names):
    w = np.zeros(len(V))
    for n in names:
        w += group_weights(body, n)
    return w


W_T = summed(names_torso)
W_A = summed(names_arm)
torso_pts = V[(W_T > 0.5) & (W_A < 0.2)]
Z_HEM = Z_HIP - 0.24          # mid/upper thigh, V4 + settei
Z_TOP = Z_SH - 0.075          # off-shoulder neckline across the upper chest
NA, NZ = 56, 34
zs = np.linspace(Z_HEM, Z_TOP, NZ)
cx_, cy_ = 0.0, float(np.median(torso_pts[:, 1]))
R = np.zeros((NZ, NA))
for i, zz in enumerate(zs):
    band_ = torso_pts[np.abs(torso_pts[:, 2] - zz) < 0.02]
    ang = np.arctan2(band_[:, 0] - cx_, -(band_[:, 1] - cy_))
    rad = np.hypot(band_[:, 0] - cx_, band_[:, 1] - cy_)
    for k in range(NA):
        a0 = -math.pi + 2 * math.pi * k / NA
        m = np.abs((ang - a0 + math.pi) % (2 * math.pi) - math.pi) < (math.pi / NA) * 1.6
        R[i, k] = rad[m].max() if m.any() else 0.0
    # fill empty sectors by circular interpolation
    good = R[i] > 0
    if good.sum() >= 3 and not good.all():
        idxs = np.arange(NA)
        R[i, ~good] = np.interp(idxs[~good], np.concatenate([idxs[good] - NA, idxs[good], idxs[good] + NA]), np.tile(R[i, good], 3))
R_raw = R.copy()
# smooth around and up; below the crotch the hull bridges both thighs (a skirt, not leggings)
for _ in range(3):
    R = (np.roll(R, 1, 1) + 2 * R + np.roll(R, -1, 1)) / 4
R[1:-1] = (R[:-2] + 2 * R[1:-1] + R[2:]) / 4
R = np.maximum(R, R_raw) + 0.012 + 0.008 * np.clip((Z_HIP - zs) / (Z_HIP - Z_HEM), 0, 1)[:, None]
R[0] += 0.006                                   # slight hem flare
dv, df, duv = [], [], []
for i, zz in enumerate(zs):
    for k in range(NA):
        a = -math.pi + 2 * math.pi * k / NA
        dv.append((cx_ + math.sin(a) * R[i, k], cy_ - math.cos(a) * R[i, k], zz))
        duv.append((k / NA, (zz - Z_HEM) / (Z_TOP - Z_HEM)))
for i in range(NZ - 1):
    for k in range(NA):
        a, b = i * NA + k, i * NA + (k + 1) % NA
        df.append((a, b, b + NA, a + NA))
# sleeves (long, to the wrist, off the shoulder): rings along upperarm01 -> lowerarm02
for side in ("L", "R"):
    chain = ["upperarm01." + side, "upperarm02." + side, "lowerarm01." + side, "lowerarm02." + side]
    p0 = bone_head(chain[0]) * 0.65 + bone_tail(chain[0]) * 0.35
    p1 = bone_tail(chain[-1])
    axis = (p1 - p0) / np.linalg.norm(p1 - p0)
    W_side = summed([g.name for g in body.vertex_groups if g.name.startswith(("upperarm", "lowerarm", "wrist", "shoulder")) and g.name.endswith("." + side)])
    arm_pts = V[W_side > 0.5]
    rel = arm_pts - p0
    tt = rel @ axis
    L_ = np.linalg.norm(p1 - p0)
    sel_ = (tt > -0.03) & (tt < L_ + 0.01)
    rel, tt, apts = rel[sel_], tt[sel_], arm_pts[sel_]
    radial = rel - np.outer(tt, axis)
    side_v = np.cross(axis, [0, 1.0, 0])
    side_v /= np.linalg.norm(side_v)
    up_v = np.cross(side_v, axis)
    ang = np.arctan2(radial @ up_v, radial @ side_v)
    rad = np.linalg.norm(radial, axis=1)
    keep_ = rad < 0.085
    rel, tt, apts, radial, ang, rad = rel[keep_], tt[keep_], apts[keep_], radial[keep_], ang[keep_], rad[keep_]
    NS, NRA = 16, 16
    base = len(dv)
    # tight knit sleeve: each ring is centred on the arm's real cross-section centroid (not the bone
    # axis) with a per-angle radius, smoothed and clamped (no puff - V4 + settei sleeves are fitted)
    for i in range(NS):
        t = i / (NS - 1) * L_
        m0 = np.abs(tt - t) < 0.02
        cen = apts[m0].mean(0) if m0.sum() > 8 else p0 + axis * t
        cen = cen - axis * float((cen - p0) @ axis - t)
        rr_ = apts[m0] - cen if m0.any() else np.zeros((1, 3))
        aa_ = np.arctan2(rr_ @ up_v, rr_ @ side_v)
        dd_ = np.linalg.norm(rr_ - np.outer(rr_ @ axis, axis), axis=1)
        med = float(np.median(dd_)) if m0.any() else 0.03
        rk = []
        for k in range(NRA):
            a = -math.pi + 2 * math.pi * k / NRA
            m = np.abs((aa_ - a + math.pi) % (2 * math.pi) - math.pi) < 0.45
            rk.append(dd_[m].max() if m.any() else med)
        rk = np.minimum(np.array(rk), med * 1.3 + 0.004)
        rk = (np.roll(rk, 1) + 2 * rk + np.roll(rk, -1)) / 4
        for k in range(NRA):
            a = -math.pi + 2 * math.pi * k / NRA
            r = rk[k] + 0.007 + (0.004 if i == NS - 1 else 0)
            c = cen + (side_v * math.cos(a) + up_v * math.sin(a)) * r
            dv.append(tuple(c))
            duv.append((k / NRA, 2.0 + t))
    for i in range(NS - 1):
        for k in range(NRA):
            a, b = base + i * NRA + k, base + i * NRA + (k + 1) % NRA
            df.append((a, b, b + NRA, a + NRA))
dme = bpy.data.meshes.new("TAMMY_dress")
dme.from_pydata(dv, [], df)
dme.update()
for p_ in dme.polygons:
    p_.use_smooth = True
DRESS = bpy.data.objects.new("TAMMY_dress", dme)
to_coll(DRESS)
kuv = dme.attributes.new("knit_uv", "FLOAT2", "POINT")
kuv.data.foreach_set("vector", np.array(duv, np.float32).ravel())
log("dress: %d verts (radial hull torso/skirt + 2 long sleeves)" % len(dme.vertices))


# ------------------------------------------------------------------ CHOKERS (V4): spiked choker + bat-wing heart choker with crosses
def neck_ring(zz):
    m = (np.abs(V[:, 2] - zz) < 0.006) & (np.abs(V[:, 0]) < 0.09) & (W_A < 0.1)
    pts = V[m]
    c = pts[:, :2].mean(0)
    rr = np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1])
    return c, float(np.percentile(rr, 90))


acc = MeshAcc()
acc_metal = MeshAcc()
acc_pink = MeshAcc()
z_c1 = Z_CHIN - 0.045
c1, r1 = neck_ring(z_c1)
for zz, hgt, c, r in ((z_c1, 0.020, c1, r1),):
    ring = [(c[0] + math.sin(a) * (r + 0.004), c[1] - math.cos(a) * (r + 0.004)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
    vv = [(x, y, zz - hgt / 2) for x, y in ring] + [(x, y, zz + hgt / 2) for x, y in ring]
    ff = [(k, (k + 1) % 40, 40 + (k + 1) % 40, 40 + k) for k in range(40)]
    acc.add(vv, ff)
for a in np.linspace(-1.9, 1.9, 9):            # spikes around the front + sides
    base_c = np.array([c1[0] + math.sin(a) * (r1 + 0.005), c1[1] - math.cos(a) * (r1 + 0.005), z_c1])
    out = np.array([math.sin(a), -math.cos(a), 0.0])
    tipp = base_c + out * 0.024
    s_ = np.cross(out, [0, 0, 1.0])
    vv = [tuple(base_c + (s_ * math.cos(t) + np.array([0, 0, 1.0]) * math.sin(t)) * 0.0065) for t in np.linspace(0, 2 * math.pi, 8, endpoint=False)] + [tuple(tipp)]
    ff = [(k, (k + 1) % 8, 8) for k in range(8)] + [tuple(range(8))[::-1]]
    acc_metal.add(vv, ff)
z_c2 = Z_SH + 0.01
c2, r2 = neck_ring(z_c2 + 0.01)
ring = [(c2[0] + math.sin(a) * (r2 + 0.006), c2[1] - math.cos(a) * (r2 + 0.006)) for a in np.linspace(0, 2 * math.pi, 40, endpoint=False)]
vv = [(x, y, z_c2 - 0.004) for x, y in ring] + [(x, y, z_c2 + 0.004) for x, y in ring]
acc.add(vv, [(k, (k + 1) % 40, 40 + (k + 1) % 40, 40 + k) for k in range(40)])
front = np.array([c2[0], c2[1] - r2 - 0.012, z_c2 - 0.02])
fy = surf_y(0.0, z_c2 - 0.02, True, front[1] + 0.01)
front[1] = fy - 0.008
# heart ring (pink), as a heart-shaped tube
heart = []
for t in np.linspace(0, 2 * math.pi, 36, endpoint=False):
    hx = 16 * math.sin(t) ** 3
    hz = 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)
    heart.append(front + np.array([hx, 0, hz]) * 0.0009)
hv_, hf_ = strand_mesh(np.array(heart + [heart[0]]), 0.004, 0.004, depth=1.0, axis_ref=front, seg=6, tip=False)
acc_pink.add(hv_, hf_)
# bat wings (flat black silhouettes either side of the heart)
wing = [(0, 0), (0.010, 0.006), (0.024, 0.012), (0.036, 0.008), (0.030, 0.001), (0.024, -0.004), (0.017, 0.000), (0.011, -0.006), (0.005, -0.002)]
for side in (-1, 1):
    pts = [front + np.array([side * (0.012 + wx), -0.001, wz]) for wx, wz in wing]
    n_ = len(pts)
    vv = [tuple(p + np.array([0, -0.0015, 0])) for p in pts] + [tuple(p + np.array([0, 0.0015, 0])) for p in pts]
    ff = [tuple(range(n_)) if side < 0 else tuple(range(n_))[::-1], tuple(range(n_, 2 * n_))[::-1] if side < 0 else tuple(range(n_, 2 * n_))]
    ff += [(k, (k + 1) % n_, n_ + (k + 1) % n_, n_ + k) for k in range(n_)]
    acc.add(vv, ff)
# little cross pendant under the heart
for (w_, h_, oz) in ((0.003, 0.016, -0.030), (0.010, 0.003, -0.026)):
    cc = front + np.array([0, -0.002, oz])
    vv = [tuple(cc + np.array([sx * w_ / 2, sy * 0.0015, sz * h_ / 2])) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
    ff = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
    acc_metal.add(vv, ff)
CHOKER = acc.obj("TAMMY_chokers_black")
SPIKES = acc_metal.obj("TAMMY_chokers_metal")
HEART = acc_pink.obj("TAMMY_choker_heart")

# ------------------------------------------------------------------ EARRINGS (accessory toggle): V4 sheet, her RIGHT ear only — studs + cross dangle. NO hoops.
ear = V[hmask & (V[:, 0] < HC[0] - FACE["hw"] * 0.55) & (np.abs(V[:, 2] - FACE["z_eye"]) < 0.04)]
ER = MeshAcc()
if len(ear):
    ec = ear.mean(0)
    rim = ear[np.argmin(ear[:, 0])]
    lobe = ear[np.argmin(ear[:, 2])]
    for p in (rim + np.array([-0.001, 0, 0.012]), rim + np.array([-0.001, 0, 0.002])):
        bs = bmesh.new()
        bmesh.ops.create_icosphere(bs, subdivisions=1, radius=0.0022)
        for v in bs.verts:
            v.co += Vector(p)
        tm = bpy.data.meshes.new("t")
        bs.to_mesh(tm)
        bs.free()
        ER.add([v.co[:] for v in tm.vertices], [tuple(p_.vertices) for p_ in tm.polygons])
        bpy.data.meshes.remove(tm)
    for (w_, h_, oz) in ((0.0025, 0.016, -0.011), (0.009, 0.0025, -0.007)):
        cc = lobe + np.array([-0.002, 0, oz])
        vv = [tuple(cc + np.array([sx * 0.0012, sy * w_ / 2, sz * h_ / 2])) for sx in (-1, 1) for sy in (-1, 1) for sz in (-1, 1)]
        ff = [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]
        ER.add(vv, ff)
EARR = ER.obj("TAMMY_earrings_V4_right")


# ------------------------------------------------------------------ binding
def weight_by(o, fn):
    vs = vco(o)
    groups = {}
    for i, p in enumerate(vs):
        for name, w in fn(i, p):
            if w <= 0:
                continue
            g = groups.get(name) or o.vertex_groups.get(name) or o.vertex_groups.new(name=name)
            groups[name] = g
            g.add([i], float(w), "REPLACE")


def arm_mod(o):
    m = o.modifiers.new("Armature", "ARMATURE")
    m.object = arm
    if o.parent is None:
        o.parent = arm
        o.matrix_parent_inverse = arm.matrix_world.inverted()
    return m


HTAG = np.array(hair.tag)
z_top_lock = Z_CHIN - 0.0
z_bot_lock = Z_SH - 0.04


def hair_w(i, p):
    if HTAG[i] in (1.0, 2.0):
        return [("head", 1.0)]
    t = float(np.clip((p[2] - z_bot_lock) / (z_top_lock - z_bot_lock), 0, 1))
    return [("head", t), ("spine01", 1 - t)]


weight_by(HAIR, hair_w)
arm_mod(HAIR)
# dress: weights transferred from the body skin (nearest face, interpolated), then applied
sel_only(DRESS)
dtw = DRESS.modifiers.new("wt", "DATA_TRANSFER")
dtw.object = body
dtw.use_vert_data = True
dtw.data_types_verts = {"VGROUP_WEIGHTS"}
dtw.vert_mapping = "POLYINTERP_NEAREST"
bpy.context.view_layer.update()
bpy.ops.object.datalayout_transfer(modifier=dtw.name)
bpy.ops.object.modifier_apply(modifier=dtw.name)
for g in list(DRESS.vertex_groups):
    if g.name.startswith("DG_"):
        DRESS.vertex_groups.remove(g)
arm_mod(DRESS)
weight_by(CHOKER, lambda i, p: [("neck02" if p[2] > (z_c1 + z_c2) / 2 else "neck01", 1.0)])
weight_by(SPIKES, lambda i, p: [("neck02" if p[2] > (z_c1 + z_c2) / 2 else "neck01", 1.0)])
weight_by(HEART, lambda i, p: [("neck01", 1.0)])
for o in (CHOKER, SPIKES, HEART):
    arm_mod(o)
weight_by(EARR, lambda i, p: [("head", 1.0)])
arm_mod(EARR)
body.parent = arm
to_coll(arm)
to_coll(body)
log("binding: hair/dress/chokers/earrings skinned to TAMMY_rig")

# hair normal proxy (smooth anime hair shading on cap + bangs)
HAIR_PROXY = proxy_ellipsoid("TAMMY_hair_normal_proxy", Vector(HCc + np.array([0, 0.004, 0.006])), tuple(HR * 1.14), "head")
hv_w = np.clip((vco(HAIR)[:, 2] - (Z_SH + 0.0)) / (Z_CHIN - Z_SH), 0, 1)
gH = HAIR.vertex_groups.new(name="DG_normal_from_proxy")
for i, w in enumerate(hv_w):
    if w > 0:
        gH.add([i], float(w) * (1.0 if HTAG[i] in (1.0, 2.0) else 0.6), "REPLACE")
dth = HAIR.modifiers.new("DG_hair_normals_xrd", "DATA_TRANSFER")
dth.object = HAIR_PROXY
dth.use_loop_data = True
dth.data_types_loops = {"CUSTOM_NORMAL"}
dth.loop_mapping = "POLYINTERP_NEAREST"
dth.vertex_group = gH.name

# ------------------------------------------------------------------ materials
HV = vco(HAIR)
theta_h = np.arctan2(HV[:, 0] - HCc[0], -(HV[:, 1] - HCc[1]))
hz = (HV[:, 2] - HCc[2]) / HR[2]
band_c = 0.50 + 0.035 * np.sin(theta_h * 15.0)
hl = ((np.abs(hz - band_c) < 0.045) & np.isin(HTAG, [1.0, 2.0]) & (np.abs(theta_h) < 2.3)).astype(np.float32)
hla = HAIR.data.color_attributes.new(name="hair_highlight", type="FLOAT_COLOR", domain="POINT")
hla.data.foreach_set("color", np.repeat(hl, 4))


def toon_extra(name, lit, shadow, deep=None, extra=None):
    mat = toon_material(name, lit, shadow, deep)
    if extra:
        extra(mat)
    return mat


def add_hair_highlight(mat):
    t = mat.node_tree
    em = [n for n in t.nodes if n.type == "EMISSION"][0]
    src = em.inputs["Color"].links[0].from_socket
    nt = NT.__new__(NT)
    nt.t, nt.x = t, 0
    at = nt.n("ShaderNodeAttribute", attribute_name="hair_highlight", attribute_type="GEOMETRY")
    col = nt.mix(at.outputs["Fac"], src, nt.rgb(COL["hair_highlight"]))
    t.links.new(col, em.inputs["Color"])


def add_knit(mat):
    t = mat.node_tree
    em = [n for n in t.nodes if n.type == "EMISSION"][0]
    src = em.inputs["Color"].links[0].from_socket
    nt = NT.__new__(NT)
    nt.t, nt.x = t, 0
    at = nt.n("ShaderNodeAttribute", attribute_name="knit_uv", attribute_type="GEOMETRY")
    sep = nt.n("ShaderNodeSeparateXYZ")
    nt.l(at.outputs["Vector"], sep.inputs[0])
    # cable-knit: braided vertical cables, drawn as thin lighter lines (2D read, not a bump map)
    wav = nt.math("SINE", nt.math("ADD", nt.math("MULTIPLY", sep.outputs[0], 2 * math.pi * 18), nt.math("MULTIPLY", nt.math("SINE", nt.math("MULTIPLY", sep.outputs[1], 90.0)), 1.4)))
    line = nt.math("GREATER_THAN", wav, 0.82)
    col = nt.mix(nt.math("MULTIPLY", line, 0.55), src, nt.rgb((0.26, 0.25, 0.28)))
    t.links.new(col, em.inputs["Color"])


MAT_HAIR = toon_extra("TAMMY_hair", COL["hair_lit"], COL["hair_shadow"], None, add_hair_highlight)
MAT_DRESS = toon_extra("TAMMY_dress_knit", COL["dress_lit"], COL["dress_shadow"], None, add_knit)
MAT_BLACK = toon_material("TAMMY_choker_black", (0.09, 0.08, 0.09), (0.03, 0.03, 0.035))
MAT_METAL = toon_material("TAMMY_metal", COL["metal_lit"], COL["metal_shadow"])
MAT_PINK = toon_material("TAMMY_heart_pink", COL["heart_pink"], (0.70, 0.38, 0.48))
for o, m, th in ((HAIR, MAT_HAIR, 0.0028), (DRESS, MAT_DRESS, 0.0025), (CHOKER, MAT_BLACK, 0.0012), (SPIKES, MAT_METAL, 0.0008),
                 (HEART, MAT_PINK, 0.0008), (EARR, MAT_METAL, 0.0005)):
    o.data.materials.append(m)
    add_outline(o, th)
add_outline(body, 0.0024, 1)

# ------------------------------------------------------------------ angle-correct silhouette cheats (Gumball/anime "fixed" 2D silhouettes)
def view_driver(key):
    fcv = key.driver_add("value")
    d = fcv.driver
    d.type = "SCRIPTED"
    d.expression = "min(1.0, abs(sin(d)) * 1.25) * f"
    v = d.variables.new()
    v.name, v.type = "d", "ROTATION_DIFF"
    v.targets[0].id, v.targets[0].bone_target = arm, "CTRL_view_aim"
    v.targets[1].id, v.targets[1].bone_target = arm, "MCH_head_fwd"
    f = d.variables.new()
    f.name, f.type = "f", "SINGLE_PROP"
    f.targets[0].id_type, f.targets[0].id, f.targets[0].data_path = "OBJECT", arm, 'pose.bones["CTRL_master"]["view_fix"]'


HAIR.shape_key_add(name="Basis")
kp = HAIR.shape_key_add(name="DG_view_profile_bangs")
for i, p in enumerate(HV):
    if HTAG[i] == 2.0 and p[2] < HCc[2] + HR[2] * 0.6:
        drop = (HCc[2] + HR[2] * 0.6 - p[2]) / (HR[2] * 0.9)
        kp.data[i].co = Vector(p) + Vector((0, -0.012 * min(1, drop), 0.003 * min(1, drop)))
view_driver(kp)
body.shape_key_add(name="Basis")
kn = body.shape_key_add(name="DG_view_profile_nose")
VB = vco(body)
nose_tip = np.array([HC[0], VB[hmask & (np.abs(VB[:, 0] - HC[0]) < 0.01) & (np.abs(VB[:, 2] - (FACE["z_eye"] - 0.035)) < 0.012), 1].min(), FACE["z_eye"] - 0.035])
for i in np.where(np.linalg.norm((VB - nose_tip) * np.array([1.4, 1.0, 1.0]), axis=1) < 0.018)[0]:
    f = 1 - np.linalg.norm((VB[i] - nose_tip) * np.array([1.4, 1.0, 1.0])) / 0.018
    kn.data[int(i)].co = Vector(VB[i]) + Vector((0, -0.005 * f, 0.001 * f))
view_driver(kn)
log("view-angle shape keys: hair bangs + nose profile, driven by CTRL_view_aim vs head")

# earrings toggle
for path in ("hide_render", "hide_viewport"):
    fcv = EARR.driver_add(path)
    fcv.driver.type = "SCRIPTED"
    fcv.driver.expression = "1 - e"
    v = fcv.driver.variables.new()
    v.name, v.type = "e", "SINGLE_PROP"
    v.targets[0].id_type, v.targets[0].id, v.targets[0].data_path = "OBJECT", arm, 'pose.bones["CTRL_master"]["earrings"]'

# ------------------------------------------------------------------ control widgets + bone collections
def widget(name, pts):
    me_ = bpy.data.meshes.new(name)
    me_.from_pydata(pts, [(i, (i + 1) % len(pts)) for i in range(len(pts))], [])
    o = bpy.data.objects.new(name, me_)
    WID.objects.link(o)
    return o


W_CIRCLE = widget("WGT_circle", [(math.cos(a), 0, math.sin(a)) for a in np.linspace(0, 2 * math.pi, 32, endpoint=False)])
W_GROUND = widget("WGT_master", [(math.cos(a) * 1.0, math.sin(a) * 1.0, 0) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)])
W_BOX = widget("WGT_box", [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)])
bc = arm.data.collections
C_CTRL = bc.new("Controls")
C_IK = bc.new("IK")
C_DEF = bc.new("Deform (FK)")
C_MCH = bc.new("Mechanism")
for b in arm.data.bones:
    if b.name in ("CTRL_master", "CTRL_face", "CTRL_eye_look", "CTRL_brow", "CTRL_view_aim"):
        C_CTRL.assign(b)
    elif b.name.startswith(("IK_", "POLE_")):
        C_IK.assign(b)
    elif b.name.startswith("MCH_"):
        C_MCH.assign(b)
    else:
        C_DEF.assign(b)
C_MCH.is_visible = False
PB["CTRL_master"].custom_shape = W_GROUND
PB["CTRL_master"].custom_shape_scale_xyz = (1.2, 1.2, 1.2)
for n in ("CTRL_face", "CTRL_eye_look", "CTRL_brow"):
    PB[n].custom_shape = W_BOX if n == "CTRL_face" else W_CIRCLE
for n in [b.name for b in arm.data.bones if b.name.startswith(("IK_", "POLE_"))]:
    PB[n].custom_shape = W_CIRCLE
    PB[n].color.palette = "THEME01" if n.startswith("IK_") else "THEME09"
PB["CTRL_master"].color.palette = "THEME03"
for n in ("CTRL_face", "CTRL_eye_look", "CTRL_brow", "CTRL_view_aim"):
    PB[n].color.palette = "THEME04"
arm.show_in_front = True
arm.data.display_type = "STICK"

# ------------------------------------------------------------------ ortho reference planes from the cut sheet parts
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("ortho_refs", os.path.join(REPO, "tools", "rig", "ortho_refs.py"))
_orefs = _ilu.module_from_spec(_spec)
_spec.loader.exec_module(_orefs)
_orefs.build(arm, COLL, REPO, log)

# rig metadata (for tools)
arm["dg_rig"] = "TAMMY_3D_ANIME v1"
arm["dg_build"] = json.dumps({"mouths": ATLAS["mouths"]["states"], "eyes": ATLAS["eyes"]["states"], "brows": ATLAS["brows"]["states"],
                              "rhubarb": ATLAS["mouths"]["rhubarb"], "face": FACE})

# ------------------------------------------------------------------ clean scene + save (linkable: everything in TAMMY_RIG)
for o in list(scene.collection.objects):
    scene.collection.objects.unlink(o)
    if not o.users_collection:
        COLL.objects.link(o)
for o in list(bpy.data.objects):
    if not o.users_collection:
        bpy.data.objects.remove(o)
for c in list(scene.collection.children):
    if c != COLL:
        scene.collection.children.unlink(c)
scene.render.engine = "BLENDER_EEVEE"
scene.view_settings.view_transform = "Standard"
scene.render.fps = 24
for p_ in arm.pose.bones:
    p_.location = (0, 0, 0)
    p_.rotation_quaternion = (1, 0, 0, 0)
bpy.context.preferences.filepaths.save_version = 0   # no .blend1 backups in the repo
bpy.ops.file.pack_all()
os.makedirs(os.path.dirname(OUT), exist_ok=True)
bpy.ops.wm.save_as_mainfile(filepath=OUT, compress=True)
log("SAVED", OUT, "%.1f MB" % (os.path.getsize(OUT) / 1e6))
