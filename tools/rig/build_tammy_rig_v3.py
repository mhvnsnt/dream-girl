#!/usr/bin/env python3
"""TAMMY FUDO — v3 PRODUCTION rig (Dream Girl). v3 = v2 body/wardrobe/swap system +
  * HAIR: the v1 hair SHAPE restored (owner t38u: "V1 hair was shaped better ... I just wanted you to
    upgrade it") on spring-bone chains (tools/rig/v3/hair_v1shape.py): Wiggle 2, body collider, wind.
  * FACE: clean vector anime face art at 8 texels/kit px (tools/rig/v3/draw_face_v3.py), bigger V4 eyes,
    narrower anime jaw, SDF-style face shadow (clean terminator in face space, head-relative light),
    hair-cast shadow band under the bangs.
  * shorter necklace chain (v2 was 1.048 m).
Built from tools/rig/build_tammy_rig_v2.py (kept unchanged; v1 and v2 .blend files kept).
--- original v2 notes follow ---
TAMMY FUDO — v2 PRODUCTION rig, turnable 3D-that-reads-2D anime rig (Dream Girl).
(v1 = tools/rig/build_tammy_rig.py, kept as-is: canon in-universe artwork, Tammy's early self-model.)

Run headless (Blender 5.2.x, MPFB 2.0.18 extension installed by
tools/rig/setup_rig_toolchain.sh):
  <blender> -b --factory-startup -P tools/rig/build_tammy_rig_v2.py -- [--out rig/tammy-3d/tammy_rig_v2.blend]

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
OUT = os.path.join(RIGDIR, "tammy_rig_v3.blend")
for i, a in enumerate(argv):
    if a == "--out":
        OUT = os.path.abspath(argv[i + 1])
P = json.load(open(os.path.join(RIGDIR, "tammy_params_v2.json")))
ATLAS = json.load(open(os.path.join(RIGDIR, "textures-v3", "face_atlas.json")))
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
set_vco(body, V2)
# ---- v2: the owner sheets DRIVE the shape (settei FR/SD silhouettes, kit head, cut-part pivots)
import importlib.util as _ilu  # noqa: E402
_sf_spec = _ilu.spec_from_file_location("sheetfit", os.path.join(REPO, "tools", "rig", "v2", "sheetfit.py"))
SF = _ilu.module_from_spec(_sf_spec)
_sf_spec.loader.exec_module(SF)
FIT = SF.fit_body(body, arm, REPO, W_HEAD, log)
V = vco(body)
hb = arm.data.bones["head"]
NECK_PIVOT = np.array(hb.head_local)
HC = V[hmask].mean(axis=0)
zmin, zmax = V[hmask, 2].min(), V[hmask, 2].max()
H = zmax - zmin
ymin = V[hmask, 1].min()
log("v2 sheet fit applied; head z %.3f-%.3f centre %s" % (zmin, zmax, HC.round(3)))
# ---- v3 anime lower face (V4: soft round cheeks, small rounded chin; v2 jaw read too heavy/square)
_fc = (np.abs(V[:, 0] - HC[0]) < 0.012) & (V[:, 1] < HC[1]) & hmask
_zc = float(V[_fc, 2].min())
_ze = _zc + (zmax - _zc) * (268.0 - 152.0) / (268.0 - 22.0)          # kit eye line
# K06 (Kumo jaw connect + fill gap): the v3 taper (17% max, chin-only) left the face wide/heavy
# front-on — S01 measured ~25-30% wider at the cheeks than V4, and the old taper never touched
# the cheeks (weight 0 at the eye line). New: the taper now REACHES the cheeks (weight 0.4 at
# the eye line -> ~8% narrower there) and runs to 26% at the chin, so the whole lower face
# slims toward V4's soft-round-cheek / small-chin shape instead of just pinching the chin.
_wz = np.clip(0.4 + 0.6 * (_ze - V[:, 2]) / (_ze - _zc + 1e-6), 0, 1.2)
_front = np.clip((HC[1] + 0.03 - V[:, 1]) / 0.05, 0, 1)              # face + jaw sides, not the nape
_wh = np.clip((W_HEAD - 0.5) / 0.45, 0, 1)
_ear = (np.abs(V[:, 0] - HC[0]) > 0.056) & (V[:, 1] > HC[1] - 0.03) & (V[:, 2] > _zc + 0.015) & (V[:, 2] < _ze + 0.035)
_keep_ear = 1.0 - _ear.astype(float)
_k = (0.26 * np.clip(_wz, 0, 1) ** 1.25) * _front * _wh * _keep_ear
V[:, 0] = HC[0] + (V[:, 0] - HC[0]) * (1.0 - _k)
# chin: a touch forward and rounder (no shelf), cheeks slightly fuller at the eye line
_chin = np.exp(-(((V[:, 0] - HC[0]) / 0.02) ** 2 + ((V[:, 2] - _zc) / 0.018) ** 2)) * _wh * (V[:, 1] < HC[1])
V[:, 1] -= 0.003 * _chin
_cheek = np.exp(-((V[:, 2] - (_ze - 0.02)) / 0.022) ** 2) * _front * _wh * (np.abs(V[:, 0] - HC[0]) > 0.03)
V[:, 0] = HC[0] + (V[:, 0] - HC[0]) * (1.0 + 0.025 * _cheek)
# ---- v3: re-smooth the fitted head. The sheet fit's per-row width/depth maps leave ~6 mm stair steps
#      (the "jagged" face + silhouette in v2). Taubin smoothing (volume-preserving) on the whole head,
#      then the face front is relaxed again as a membrane (pinned rim) and a small anime nose tip restored.
_WN = group_weights(body, "neck01") + group_weights(body, "neck02") + W_HEAD
_hh = np.where(_WN > 0.6)[0]
_mx2 = max(len(NB[i]) for i in _hh)
_nbi2 = np.array([NB[i] + [NB[i][0]] * (_mx2 - len(NB[i])) for i in _hh])
_nbw2 = np.array([[1.0] * len(NB[i]) + [0.0] * (_mx2 - len(NB[i])) for i in _hh])
_nbw2 /= _nbw2.sum(axis=1, keepdims=True)
_ramp = (np.clip((_WN[_hh] - 0.6) / 0.3, 0, 1) * _keep_ear[_hh])[:, None]
for _it in range(40):
    for _lam in (0.55, -0.58):
        _avg = (V[_nbi2] * _nbw2[:, :, None]).sum(axis=1)
        V[_hh] += _lam * _ramp * (_avg - V[_hh])
for _it in range(400):
    V[idx] = (V[_nbi] * _nbw[:, :, None]).sum(axis=1)
_zch = float(V[(np.abs(V[:, 0] - HC[0]) < 0.012) & (V[:, 1] < HC[1]) & hmask, 2].min())
_zcr = float(V[hmask, 2].max())
# convex anime face: the relaxed membrane is flat/concave under the eyes in 3/4 view; fill it out to the
# head ellipsoid (round cheeks, V4), then relax lightly so the fill blends.
_yy = V[hmask & ~_ear, 1]
_ry, _cyy = (_yy.max() - _yy.min()) / 2, (_yy.max() + _yy.min()) / 2
_rz, _czz = (_zcr - _zch) / 2 * 1.02, (_zcr + _zch) / 2
_bx = V[hmask & ~_ear & (np.abs(V[:, 2] - _ze) < 0.02), 0]
_rx = (np.percentile(_bx, 99) - np.percentile(_bx, 1)) / 2
for _it in range(3):
    _q = 1 - ((V[idx, 0] - HC[0]) / _rx) ** 2 - ((V[idx, 2] - _czz) / _rz) ** 2
    _ye = _cyy - _ry * np.sqrt(np.clip(_q, 0, 1)) * 0.985
    _m = _q > 0.02
    V[idx[_m], 1] = np.minimum(V[idx[_m], 1], _ye[_m])
    for _j in range(25):
        V[idx] = (V[_nbi] * _nbw[:, :, None]).sum(axis=1)
_zn = _zcr - (196.0 - 22.0) / (268.0 - 22.0) * (_zcr - _zch)
_yf = float(V[hmask & (np.abs(V[:, 0] - HC[0]) < 0.01) & (np.abs(V[:, 2] - _zn) < 0.01), 1].min())
_dn = np.exp(-(((V[:, 0] - HC[0]) / 0.009) ** 2 + ((V[:, 2] - _zn) / 0.013) ** 2)) * hmask * (V[:, 1] < HC[1])
V[:, 1] -= 0.0065 * _dn
set_vco(body, V)
log("v3 jaw taper: max %.1f%% narrower at the chin; head Taubin-smoothed (%d verts), face membrane re-relaxed" % (100 * _k.max(), len(_hh)))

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
ftip = E.new("MCH_face_tip")              # v3: head-forward probe for the SDF face shadow (world yaw of the face)
ftip.head = Vector((HC[0], HC[1] - 0.10, HC[2]))
ftip.tail = ftip.head + Vector((0, -0.02, 0))
ftip.parent = head_e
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
for n in ctrl_names + ["MCH_head_fwd", "MCH_face_tip"]:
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
            v.targets[0].transform_space = spec[2] if len(spec) > 2 else "LOCAL_SPACE"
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
TEX = os.path.join(RIGDIR, "textures-v3")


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


def sdf_face_lit(nt, lit_nl):
    """v3: SDF-style anime face shadow (Genshin / UTS 'face shadow map' idea, evaluated analytically in
    FaceKit space): the terminator is a smooth curve on the face drawing that sweeps with the light's
    azimuth RELATIVE to the head (so it never zig-zags along triangles like N.L on a low-poly face).
    Front light = clean lit face; side light = shadow on the far half bending round the cheek + nose."""
    yaw = nt.value(0.0)
    drv(yaw.outputs[0], "default_value", None, "atan2(x1 - x0, -(y1 - y0))",
        [("x1", "TRANSFORMS", ("MCH_face_tip", "LOC_X", "WORLD_SPACE")), ("y1", "TRANSFORMS", ("MCH_face_tip", "LOC_Y", "WORLD_SPACE")),
         ("x0", "TRANSFORMS", ("MCH_head_fwd", "LOC_X", "WORLD_SPACE")), ("y0", "TRANSFORMS", ("MCH_head_fwd", "LOC_Y", "WORLD_SPACE"))])
    rel = nt.math("SUBTRACT", nt.math("RADIANS", prop_value(nt, "light_az", default=35.0)), yaw.outputs[0])
    s_ = nt.math("SINE", rel)
    c_ = nt.math("COSINE", rel)
    uvn = nt.n("ShaderNodeUVMap", uv_map="FaceKit")
    sep = nt.n("ShaderNodeSeparateXYZ")
    nt.l(uvn.outputs[0], sep.inputs[0])
    xn = nt.math("DIVIDE", nt.math("SUBTRACT", nt.math("MULTIPLY", sep.outputs[0], 250.0), 125.0), 87.0)
    yn = nt.math("DIVIDE", nt.math("SUBTRACT", nt.math("MULTIPLY", nt.math("SUBTRACT", 1.0, sep.outputs[1]), 370.0), 152.0), 116.0)
    sgn = nt.math("SUBTRACT", nt.math("MULTIPLY", nt.math("GREATER_THAN", s_, 0.0), 2.0), 1.0)
    notch = nt.math("EXPONENT", nt.math("MULTIPLY", nt.math("POWER", nt.math("DIVIDE", nt.math("SUBTRACT", yn, 0.40), 0.13), 2.0), -1.0))
    bend = nt.math("SUBTRACT", nt.math("MULTIPLY", nt.math("MULTIPLY", yn, yn), 0.16), nt.math("MULTIPLY", notch, 0.14))
    d_ = nt.math("SUBTRACT", nt.math("MULTIPLY", xn, sgn), bend)
    thr = nt.math("ADD", nt.math("ADD", -1.6, nt.math("MULTIPLY", nt.math("POWER", nt.math("ABSOLUTE", s_), 0.85), 1.5)),
                  nt.math("MULTIPLY", nt.math("MAXIMUM", nt.math("MULTIPLY", c_, -1.0), 0.0), 3.0))
    lit_face = nt.math("GREATER_THAN", d_, thr)
    fm = nt.n("ShaderNodeAttribute", attribute_name="face_mask", attribute_type="GEOMETRY").outputs["Fac"]
    on = nt.math("GREATER_THAN", fm, 0.5)
    return nt.mix(on, lit_nl, lit_face) if False else nt.math("ADD", nt.math("MULTIPLY", on, lit_face),
                                                              nt.math("MULTIPLY", nt.math("SUBTRACT", 1.0, on), lit_nl)), on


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
    face_on = None
    if face:
        lit_f, face_on = sdf_face_lit(nt, lit_f)
    col = nt.mix(lit_f, nt.rgb(shadow), nt.rgb(lit))
    if deep:
        deep_f = nt.math("LESS_THAN", ndl, nt.math("SUBTRACT", thr, 0.55))  # step 2 (3-tone core shadow)
        if face_on is not None:
            deep_f = nt.math("MULTIPLY", deep_f, nt.math("SUBTRACT", 1.0, face_on))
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
    # K18 (Kumo 9:37 sketchier outline): a fine noise wobble on the ink so the line reads
    # hand-drawn, not a perfect digital stroke. The noise (object-space, scale 40) nudges the
    # mix between a 0.7x and a 1.3x ink around the base colour — about +/-9% value, subtle.
    noise = nt.n("ShaderNodeTexNoise", noise_dimensions="3D", in_Scale=40.0, in_Detail=2.0, in_Roughness=0.7)
    nt.l(geo.outputs["Position"], noise.inputs["Vector"])
    wob = nt.math("MULTIPLY", nt.math("SUBTRACT", noise.outputs["Fac"], 0.5), 0.30)
    fac = nt.math("ADD", 0.5, wob)
    ink = COL["outline"]
    col = nt.mix(fac, nt.rgb(tuple(v * 0.7 for v in ink)), nt.rgb(tuple(min(1.0, v * 1.3) for v in ink)))
    em = nt.n("ShaderNodeEmission")
    nt.l(col, em.inputs["Color"])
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
# v3: one level of Catmull-Clark before the normal transfer = smooth silhouettes + clean toon terminators
_sd = body.modifiers.new("DG_smooth_subd", "SUBSURF")
_sd.levels = 1
_sd.render_levels = 1
_sd.uv_smooth = "PRESERVE_BOUNDARIES"
body.modifiers.move(len(body.modifiers) - 1, list(body.modifiers).index(dt))
log("head normal proxy + data transfer; body modifiers %s" % [m.name for m in body.modifiers])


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
Z_WAIST = float(bone_head("spine03")[2])
_bm = (V[:, 2] > Z_WAIST) & (V[:, 2] < Z_SH - 0.03) & (np.abs(V[:, 0]) < 0.09)
Z_BUST = float(V[_bm][np.argmin(V[_bm][:, 1]), 2])      # bust apex (most forward chest point)
Z_HIP = float(bone_head("upperleg01.L")[2])
SH_X = float(bone_head("upperarm01.L")[0])
z_brow = FACE["z_eye"] + 0.25 * (FACE["z_crown"] - FACE["z_eye"])
log("landmarks: shoulder z %.3f bust z %.3f waist z %.3f hip z %.3f shoulder x %.3f" % (Z_SH, Z_BUST, Z_WAIST, Z_HIP, SH_X))
# (v2: hair is built AFTER the dress + chokers, as simulated clumps on bone chains - see tools/rig/v2/hair_chains.py)


# ------------------------------------------------------------------ DRESS v2: black OFF-SHOULDER CABLE-KNIT SWEATER DRESS with long sleeves (V4)
names_torso = [g.name for g in body.vertex_groups if g.name.startswith(("spine", "pelvis", "breast", "upperleg", "root"))]
names_arm = [g.name for g in body.vertex_groups if g.name.startswith(("upperarm", "lowerarm", "wrist", "finger", "metacarpal", "shoulder", "clavicle"))]


def summed(names):
    w = np.zeros(len(V))
    for n in names:
        w += group_weights(body, n)
    return w


W_T = summed(names_torso)
W_A = summed(names_arm)
W_L = summed([g.name for g in body.vertex_groups if g.name.startswith(("upperleg", "lowerleg"))])
torso_pts = V[(W_A < 0.05) & (W_HEAD < 0.05) & ((W_T > 0.3) | (W_L > 0.3))]
Z_HEM = Z_HIP - 0.105                     # V4 length (owner note t21u): high on the thigh, a short sweater dress; settei hem is zY(486)
Z_TOP = Z_SH - 0.060                      # off-shoulder neckline across the upper chest / upper arms (V4)
NA, NZ = 64, 40
zs = np.linspace(Z_HEM, Z_TOP, NZ)
cx_, cy_ = 0.0, float(np.median(torso_pts[:, 1]))
# outer envelope by ray casts (from outside toward the body axis) against the torso + legs skin only:
# no vertex-sampling gaps, wide hips are kept (v2 fix: the old percentile/median clamp cut the hips)
_tl = (W_A < 0.05) & (W_HEAD < 0.05)
_bmT = bmesh.new()
_bmT.from_mesh(body.data)
_bmT.verts.ensure_lookup_table()
_tri = [tuple(v.index for v in f.verts) for f in _bmT.faces if all(_tl[v.index] for v in f.verts)]
from mathutils.bvhtree import BVHTree as _BVH  # noqa: E402
TL_BVH = _BVH.FromPolygons([v.co.copy() for v in _bmT.verts], _tri)
_bmT.free()
R = np.zeros((NZ, NA))
for i, zz in enumerate(zs):
    for k in range(NA):
        a0 = -math.pi + 2 * math.pi * k / NA
        d_ = Vector((math.sin(a0), -math.cos(a0), 0.0))
        o_ = Vector((cx_, cy_, zz)) + d_ * 0.8
        hit = TL_BVH.ray_cast(o_, -d_, 0.8)
        R[i, k] = (0.8 - hit[3]) if hit[0] is not None else 0.0
    good = R[i] > 0
    if good.sum() >= 3 and not good.all():
        idxs = np.arange(NA)
        R[i, ~good] = np.interp(idxs[~good], np.concatenate([idxs[good] - NA, idxs[good], idxs[good] + NA]), np.tile(R[i, good], 3))
R_raw = R.copy()
for _ in range(4):
    R = (np.roll(R, 1, 1) + 2 * R + np.roll(R, -1, 1)) / 4
for _ in range(2):
    R[1:-1] = (R[:-2] + 2 * R[1:-1] + R[2:]) / 4
# a sweater, not a bodycon: ease everywhere, falls straight from the bust/hips (no cling under the bust)
R = np.maximum(R, R_raw) + 0.011
bust_i = int(np.argmin(np.abs(zs - Z_BUST)))
for i in range(bust_i - 1, -1, -1):           # under the bust the knit hangs from the bust line, easing to the hips
    R[i] = np.maximum(R[i], R[i + 1] * (0.935 if zs[i] > Z_WAIST else 0.94))   # v3: fitted knit, less boxy (V4)
hip_i = int(np.argmin(np.abs(zs - Z_HIP)))
for i in range(hip_i - 1, -1, -1):           # skirt below the hips drops straight (bridges the thighs)
    R[i] = np.maximum(R[i], R[i + 1] * 0.985)
# v3: soft vertical drape folds hanging from the bust (fade out where the knit is tight over the hips)
_fz = np.clip((zs - Z_HIP) / max(1e-6, Z_BUST - Z_HIP), 0, 1)[:, None] * np.clip((Z_BUST + 0.02 - zs) / 0.05, 0, 1)[:, None]
_fa = np.linspace(-math.pi, math.pi, NA, endpoint=False)[None, :]
R = R * (1.0 + _fz * (0.010 * np.sin(_fa * 9 + 0.7) + 0.006 * np.sin(_fa * 17 + 2.1)))
dv, df, dkn, drb = [], [], [], []
circ = 2 * math.pi * float(np.median(R))
for i, zz in enumerate(zs):
    for k in range(NA):
        a = -math.pi + 2 * math.pi * k / NA
        dv.append((cx_ + math.sin(a) * R[i, k], cy_ - math.cos(a) * R[i, k], zz))
        dkn.append((k / NA * circ, zz))
        drb.append(1.0 if zz < Z_HEM + 0.045 else 0.0)        # ribbed hem band (V4)
for i in range(NZ - 1):
    for k in range(NA):
        a, b = i * NA + k, i * NA + (k + 1) % NA
        df.append((a, b, b + NA, a + NA))
TOP_RING = [dv[(NZ - 1) * NA + k] for k in range(NA)]
# sleeves: long, fitted, ribbed cuff at the wrist; they start AT the off-shoulder band on the upper arm
SLEEVE_TOP = {}
for side in ("L", "R"):
    chain = ["upperarm01." + side, "upperarm02." + side, "lowerarm01." + side, "lowerarm02." + side]
    p0 = bone_head(chain[0]) * 0.72 + bone_tail(chain[0]) * 0.28
    p1 = bone_tail(chain[-1]) + (bone_tail(chain[-1]) - bone_head(chain[-1])) / np.linalg.norm(bone_tail(chain[-1]) - bone_head(chain[-1])) * 0.012
    axis = (p1 - p0) / np.linalg.norm(p1 - p0)
    W_side = summed([g.name for g in body.vertex_groups if g.name.startswith(("upperarm", "lowerarm", "wrist", "shoulder")) and g.name.endswith("." + side)])
    apts = V[W_side > 0.5]
    tt = (apts - p0) @ axis
    L_ = np.linalg.norm(p1 - p0)
    sel_ = (tt > -0.04) & (tt < L_ + 0.01)
    apts, tt = apts[sel_], tt[sel_]
    side_v = np.cross(axis, [0, 1.0, 0])
    side_v /= np.linalg.norm(side_v)
    up_v = np.cross(side_v, axis)
    NS, NRA = 22, 20
    base = len(dv)
    rings = []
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
            rk.append(np.percentile(dd_[m], 95) if m.sum() > 2 else med)
        rk = np.minimum(np.array(rk), med * 1.3 + 0.004)
        for _ in range(2):
            rk = (np.roll(rk, 1) + 2 * rk + np.roll(rk, -1)) / 4
        cuff = t > L_ - 0.05
        ease = 0.006 if cuff else 0.009 + 0.004 * (t / L_)          # slightly looser knit toward the forearm, snug cuff
        ring = []
        for k in range(NRA):
            a = -math.pi + 2 * math.pi * k / NRA
            c = cen + (side_v * math.cos(a) + up_v * math.sin(a)) * (rk[k] + ease)
            dv.append(tuple(c))
            dkn.append((k / NRA * 2 * math.pi * (med + ease), 3.0 + t))
            drb.append(1.0 if cuff else 0.0)
            ring.append(c)
        rings.append(ring)
    SLEEVE_TOP[side] = np.array(rings[0])
    for i in range(NS - 1):
        for k in range(NRA):
            a, b = base + i * NRA + k, base + i * NRA + (k + 1) % NRA
            df.append((a, b, b + NRA, a + NRA))
# off-shoulder fold band (V4: the folded ribbed collar runs across the chest and over both upper arms)
_pts = np.concatenate([np.array(TOP_RING), SLEEVE_TOP["L"], SLEEVE_TOP["R"]])
_ang = np.arctan2(_pts[:, 0], -(_pts[:, 1] - cy_))
_rad = np.hypot(_pts[:, 0], _pts[:, 1] - cy_)
NB_ = 72
band_path = []
for k in range(NB_):
    a = -math.pi + 2 * math.pi * k / NB_
    m = np.abs((_ang - a + math.pi) % (2 * math.pi) - math.pi) < 0.12
    j = np.where(m)[0]
    if not len(j):
        continue
    jj = j[np.argmax(_rad[j])]
    band_path.append([cx_ + math.sin(a) * _rad[jj], cy_ - math.cos(a) * _rad[jj], _pts[jj, 2]])
band_path = np.array(band_path)
for _ in range(3):
    band_path = (np.roll(band_path, 1, 0) + 2 * band_path + np.roll(band_path, -1, 0)) / 4
bv, bf = strand_mesh(np.concatenate([band_path, band_path[:1]]), 0.034, 0.034, depth=0.55, axis_ref=None, seg=10, tip=False)
base = len(dv)
dv += [tuple(p) for p in bv]
df += [tuple(i + base for i in f_) for f_ in bf]
dkn += [(float(i // 10) * 0.012, 5.0) for i in range(len(bv))]
drb += [1.0] * len(bv)
dme = bpy.data.meshes.new("TAMMY_dress")
dme.from_pydata(dv, [], df)
dme.update()
_bmd = bmesh.new()
_bmd.from_mesh(dme)
bmesh.ops.recalc_face_normals(_bmd, faces=_bmd.faces)     # outward normals (inverted-hull outline + culling need them)
_bmd.to_mesh(dme)
_bmd.free()
for p_ in dme.polygons:
    p_.use_smooth = True
DRESS = bpy.data.objects.new("TAMMY_dress", dme)
to_coll(DRESS)
kuv = dme.attributes.new("knit_uv", "FLOAT2", "POINT")
kuv.data.foreach_set("vector", np.array(dkn, np.float32).ravel())
kra = dme.color_attributes.new(name="knit_rib", type="FLOAT_COLOR", domain="POINT")
kra.data.foreach_set("color", np.repeat(np.array(drb, np.float32), 4))
log("dress v2: %d verts (sweater hull + 2 long sleeves + off-shoulder fold band; ribbed hem/cuffs/band)" % len(dme.vertices))


# ------------------------------------------------------------------ CHOKERS (V4): spiked choker + bat-wing heart choker with crosses
def neck_ring(zz):
    m = (np.abs(V[:, 2] - zz) < 0.006) & (np.abs(V[:, 0]) < 0.09) & (W_A < 0.1) & (W_HEAD < 0.5)   # v3: neck only, not the jaw
    pts = V[m]
    c = pts[:, :2].mean(0)
    rr = np.hypot(pts[:, 0] - c[0], pts[:, 1] - c[1])
    return c, float(np.percentile(rr, 90))


_hc_spec = _ilu.spec_from_file_location("hair_chains", os.path.join(REPO, "tools", "rig", "v2", "hair_chains.py"))
HCH = _ilu.module_from_spec(_hc_spec)
_hc_spec.loader.exec_module(HCH)
acc = MeshAcc()
acc_metal = MeshAcc()
acc_pink = MeshAcc()
acc_ink = MeshAcc()
BODY_BVH = HCH.collider_bvh([body])


def on_skin(p, lift):
    """nearest skin point + normal, lifted by `lift` along the normal"""
    loc, nrm, _, _ = BODY_BVH.find_nearest(Vector(p), 0.2)
    n = np.array(nrm)
    return np.array(loc) + n * lift, n


# V4 measurements (main panel, sheet px) converted with the neck width: neck 80 px across.
z_c1 = Z_CHIN - 0.038              # v3: V4 choker sits snug under the jaw (v2 sat on the trapezius flare: wide band, 0.8 m chain)
c1, r1 = neck_ring(z_c1)
# v3: the neck is an ellipse (deep, forward-leaning throat): fit the band to it instead of a circle of the
# 90th-percentile radius (that circle floated 3-4 cm off the sides of the neck)
_nm = (np.abs(V[:, 2] - z_c1) < 0.006) & (np.abs(V[:, 0]) < 0.09) & (W_A < 0.1) & (W_HEAD < 0.5)
_np_ = V[_nm]
_nx = V[(np.abs(V[:, 2] - z_c1) < 0.006) & (np.abs(V[:, 0]) < 0.09) & (W_A < 0.1)]
NE_rx = float(np.percentile(np.abs(_nx[:, 0] - c1[0]), 98))
NE_ry = float((_np_[:, 1].max() - _np_[:, 1].min()) / 2)
c1 = np.array([c1[0], float((_np_[:, 1].max() + _np_[:, 1].min()) / 2)])
r1 = (NE_rx + NE_ry) / 2


def neck_r(a, pad=0.0):
    """radius of the neck ellipse (+pad) toward angle a (0 = front -Y, + = her left +X)"""
    return 1.0 / math.sqrt((math.sin(a) / (NE_rx + pad)) ** 2 + (math.cos(a) / (NE_ry + pad)) ** 2)


V4PX = 2 * (r1 + 0.004) / 80.0
# spiked choker: tall black band (~19 px)
BAND_H = 19 * V4PX
ring = [(c1[0] + math.sin(a) * neck_r(a, 0.004), c1[1] - math.cos(a) * neck_r(a, 0.004)) for a in np.linspace(0, 2 * math.pi, 48, endpoint=False)]
vv = [(x, y, z_c1 - BAND_H / 2) for x, y in ring] + [(x, y, z_c1 + BAND_H / 2) for x, y in ring]
vv += [(c1[0] + (x - c1[0]) * 1.06, c1[1] + (y - c1[1]) * 1.06, z_c1 - BAND_H / 2) for x, y in ring]
vv += [(c1[0] + (x - c1[0]) * 1.06, c1[1] + (y - c1[1]) * 1.06, z_c1 + BAND_H / 2) for x, y in ring]
ff = [(k, (k + 1) % 48, 48 + (k + 1) % 48, 48 + k) for k in range(48)]
ff += [(96 + k, 144 + k, 144 + (k + 1) % 48, 96 + (k + 1) % 48) for k in range(48)]
ff += [(k, 96 + k, 96 + (k + 1) % 48, (k + 1) % 48) for k in range(48)]
ff += [(48 + k, 48 + (k + 1) % 48, 144 + (k + 1) % 48, 144 + k) for k in range(48)]
acc.add(vv, ff)
# V4 spikes: long silver cones; front ones angle down, side ones point out sideways (7 around the front half)
for a, down in ((-1.75, 0.10), (-1.05, 0.35), (-0.40, 0.55), (0.40, 0.55), (1.05, 0.35), (1.75, 0.10), (0.0, 0.62)):
    if a == 0.0:
        continue
    out = np.array([math.sin(a), -math.cos(a), 0.0])
    base_c = np.array([c1[0], c1[1], z_c1]) + out * (neck_r(a, 0.004) * 1.06 + 0.002)
    d_ = out * math.cos(down) - np.array([0, 0, 1.0]) * math.sin(down)
    tipp = base_c + d_ * 16 * V4PX
    s_ = np.cross(d_, [0, 0, 1.0])
    s_ /= np.linalg.norm(s_)
    u_ = np.cross(s_, d_)
    vv = [tuple(base_c + (s_ * math.cos(t) + u_ * math.sin(t)) * 3.6 * V4PX) for t in np.linspace(0, 2 * math.pi, 10, endpoint=False)] + [tuple(tipp)]
    acc_metal.add(vv, [(k, (k + 1) % 10, 10) for k in range(10)] + [tuple(range(10))[::-1]])
# ---- heart pendant on a REAL CHAIN that goes all the way round the neck (owner note t21u)
front_top, n_front = on_skin(np.array([c1[0], c1[1] - NE_ry - 0.006, z_c1 - BAND_H / 2 - 16 * V4PX]), 0.004)
z_back = z_c1 - BAND_H / 2 - 0.006
path = []
for a in np.linspace(0, 2 * math.pi, 200, endpoint=False):
    f_ = ((1 + math.cos(a)) / 2) ** 4                      # 1 at the front, 0 at the back
    zz = z_back * (1 - f_) + front_top[2] * f_
    d_ = Vector((math.sin(a), -math.cos(a), 0.0))
    hit = BODY_BVH.ray_cast(Vector((c1[0], c1[1], zz)), d_, 0.4)
    pt = np.array(hit[0]) + np.array(d_) * 0.0016
    path.append(pt)
path = np.array(path)
for _ in range(6):                                         # relax so the links sit in an even, hanging curve
    path = 0.5 * path + 0.25 * (np.roll(path, 1, 0) + np.roll(path, -1, 0))
    path = np.array([on_skin(q, 0.0016)[0] if True else q for q in path])
seglen = np.linalg.norm(np.roll(path, -1, 0) - path, axis=1)
cum = np.concatenate([[0], np.cumsum(seglen)])
LINK_L, LINK_W, WIRE = 0.0050, 0.0030, 0.00065
PITCH = LINK_L - 2 * WIRE * 1.6
n_links = int(cum[-1] / PITCH)
closed = np.vstack([path, path[:1]])
for k in range(n_links):
    t = k * cum[-1] / n_links
    j = int(np.searchsorted(cum, t, side="right") - 1)
    j = min(j, len(path) - 1)
    f_ = (t - cum[j]) / max(seglen[j], 1e-9)
    c_ = closed[j] * (1 - f_) + closed[j + 1] * f_
    T = closed[j + 1] - closed[j]
    T /= np.linalg.norm(T)
    _, nrm = on_skin(c_, 0)
    B = np.cross(T, nrm)
    B /= np.linalg.norm(B)
    N = np.cross(B, T)
    side_ax = B if k % 2 == 0 else N                       # alternate link planes (real interlocking chain)
    vv, ff = [], []
    NU, NV = 12, 4
    for iu in range(NU):
        u = 2 * math.pi * iu / NU
        cc = c_ + T * math.cos(u) * (LINK_L / 2 - WIRE) + side_ax * math.sin(u) * (LINK_W / 2 - WIRE)
        rad = T * math.cos(u) + side_ax * math.sin(u)
        rad /= np.linalg.norm(rad)
        nx = np.cross(side_ax, T)
        for iv in range(NV):
            w = 2 * math.pi * iv / NV
            vv.append(tuple(cc + (rad * math.cos(w) + nx * math.sin(w)) * WIRE))
    for iu in range(NU):
        for iv in range(NV):
            a0 = iu * NV + iv
            a1 = ((iu + 1) % NU) * NV + iv
            a2 = ((iu + 1) % NU) * NV + (iv + 1) % NV
            a3 = iu * NV + (iv + 1) % NV
            ff.append((a0, a1, a2, a3))
    acc_metal.add(vv, ff)
log("necklace: %d interlocking links on a closed %.3f m chain around the neck (r1 %.3f, z_c1 %.3f, front z %.3f, back z %.3f)" % (n_links, cum[-1], r1, z_c1, front_top[2], z_back) + " neck ellipse %.3f x %.3f" % (NE_rx, NE_ry))
# heart: pink face + black frame + silver rim, hanging under the chain's lowest link; tilted to the chest normal
HW_ = 32 * V4PX                                            # V4 heart width
Hn = n_front / np.linalg.norm(n_front)
Hx = np.cross([0, 0, 1.0], Hn)
Hx /= np.linalg.norm(Hx)
Hz = np.cross(Hn, Hx)
Hz = -Hz if Hz[2] < 0 else Hz
heart2d = []
for t in np.linspace(0, 2 * math.pi, 40, endpoint=False):
    heart2d.append((16 * math.sin(t) ** 3, 13 * math.cos(t) - 5 * math.cos(2 * t) - 2 * math.cos(3 * t) - math.cos(4 * t)))
heart2d = np.array(heart2d) / 32.0 * HW_
hc = front_top - Hz * (heart2d[:, 1].max() + 0.0035) + Hn * 0.0012
on_ = lambda x, z, d: tuple(hc + Hx * x + Hz * z + Hn * d)  # noqa: E731
ring_o = [on_(x * 1.0, z * 1.0, 0.0012) for x, z in heart2d]
ring_i = [on_(x * 0.74, z * 0.74 + 0.0006, 0.0016) for x, z in heart2d]
vv = ring_o + ring_i + [on_(0, 0.0006, 0.0016)]
nH = len(heart2d)
acc_pink.add([v for v in ring_i] + [on_(0, 0.0006, 0.0018)], [(k, (k + 1) % nH, nH) for k in range(nH)][::1])
vv = ring_o + ring_i + [on_(x * 1.0, z * 1.0, -0.0012) for x, z in heart2d]
ff = [(k, (k + 1) % nH, nH + (k + 1) % nH, nH + k) for k in range(nH)] + [(2 * nH + k, 2 * nH + (k + 1) % nH, (k + 1) % nH, k) for k in range(nH)]
ff += [tuple(range(2 * nH, 3 * nH))[::-1]]
acc.add(vv, ff)
hv_, hf_ = strand_mesh(np.array([np.array(v) for v in ring_o] + [np.array(ring_o[0])]), 0.0011, 0.0011, depth=1.0, axis_ref=hc - Hn, seg=6, tip=False)
acc_metal.add(hv_, hf_)
# jump ring linking heart and chain
jr = [tuple(front_top - Hz * 0.0022 + (Hz * math.cos(u) + Hn * math.sin(u)) * 0.0022 + Hx * 0.0) for u in np.linspace(0, 2 * math.pi, 10, endpoint=False)]
hv_, hf_ = strand_mesh(np.array([np.array(v) for v in jr] + [np.array(jr[0])]), 0.0008, 0.0008, depth=1.0, axis_ref=front_top + Hx, seg=4, tip=False)
acc_metal.add(hv_, hf_)
# bat wings (V4): span 142 px, scalloped lower edge, silver rib lines; laid on the chest
WSP = 142 * V4PX / 2
wing = [(0.00, 0.10), (0.18, 0.30), (0.45, 0.42), (0.75, 0.48), (1.00, 0.30), (0.86, 0.10), (0.80, -0.05), (0.66, 0.02),
        (0.56, -0.16), (0.44, -0.06), (0.32, -0.22), (0.20, -0.10), (0.06, -0.18)]
for side in (-1, 1):
    pts = []
    for wx, wz in wing:
        q = hc + Hx * side * (HW_ * 0.42 + wx * (WSP - HW_ * 0.42)) + Hz * (wz * WSP * 0.42 + HW_ * 0.12)
        q, _ = on_skin(q, 0.0022)
        pts.append(q)
    pts = np.array(pts)
    cen = pts.mean(0)
    _, nW = on_skin(cen, 0)
    vv = [tuple(q + nW * 0.0009) for q in pts] + [tuple(q - nW * 0.0009) for q in pts]
    n_ = len(pts)
    fan_t = [tuple(cen + nW * 0.0009)]
    vv += fan_t + [tuple(cen - nW * 0.0009)]
    ff = [(k, (k + 1) % n_, 2 * n_) for k in range(n_)] + [((k + 1) % n_ + n_, k + n_, 2 * n_ + 1) for k in range(n_)]
    ff += [(k, n_ + k, n_ + (k + 1) % n_, (k + 1) % n_) for k in range(n_)]
    if side < 0:
        ff = [f[::-1] for f in ff]
    acc.add(vv, ff)
    for tip_i in (3, 5, 8, 10):                            # silver wing bones
        rib = np.array([pts[0] * 0.6 + pts[1] * 0.4, pts[tip_i]]) + nW * 0.0014
        hv_, hf_ = strand_mesh(np.array([rib[0] + (rib[1] - rib[0]) * t_ for t_ in np.linspace(0, 1, 6)]), 0.0007, 0.0004, depth=1.0, axis_ref=rib[0] - nW, seg=4, tip=False)
        acc_metal.add(hv_, hf_)
# chest cross tattoos (V4: two small crosses below the heart), thin ink decals on the skin
for dx, dz in ((8.5, -30.0), (45.0, -20.0)):
    cc0 = hc + Hx * dx * V4PX + Hz * dz * V4PX
    cc0, nC = on_skin(cc0, 0.0006)
    cx_ = np.cross([0, 0, 1.0], nC)
    cx_ /= np.linalg.norm(cx_)
    cz_ = np.cross(nC, cx_)
    for (w_, h_, oz) in ((1.5 * V4PX, 13 * V4PX, 0.0), (8 * V4PX, 1.5 * V4PX, 2.5 * V4PX)):
        q = cc0 + cz_ * oz
        vv = [tuple(q + cx_ * sx * w_ / 2 + cz_ * sz * h_ / 2) for sx, sz in ((-1, -1), (1, -1), (1, 1), (-1, 1))]
        acc_ink.add(vv, [(0, 1, 2, 3)])
CHOKER = acc.obj("TAMMY_chokers_black")
SPIKES = acc_metal.obj("TAMMY_chokers_metal")
HEART = acc_pink.obj("TAMMY_choker_heart")
CHEST_INK = acc_ink.obj("TAMMY_chest_cross_tattoos")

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

# ------------------------------------------------------------------ v3 HANDS: long nude-pink COFFIN nails + silver rings (V4 sheet: "nail art = coffin nails")
NL = MeshAcc()
RG = MeshAcc()
NAIL_BONE, RING_BONE = [], []


def _surf_along(p, n, reach=0.03):
    """first body hit coming down -n onto p (the finger's dorsal surface)"""
    hit = BODY_BVH.ray_cast(Vector(p + n * reach), Vector(-n), reach * 2)
    return None if hit[0] is None else np.array(hit[0])


for side in ("L", "R"):
    def bh_(n):
        return bone_head("%s.%s" % (n, side)), bone_tail("%s.%s" % (n, side))
    i0, _ = bh_("finger2-1")
    p0, _ = bh_("finger5-1")
    curl = np.zeros(3)
    for f in (2, 3, 4, 5):
        a_, b_ = bh_("finger%d-1" % f)
        c_, d_ = bh_("finger%d-3" % f)
        curl += (d_ - c_) / np.linalg.norm(d_ - c_) - (b_ - a_) / np.linalg.norm(b_ - a_)
    mid_h, mid_t = bh_("finger3-1")
    dmid = (mid_t - mid_h) / np.linalg.norm(mid_t - mid_h)
    nh = np.cross(dmid, p0 - i0)
    nh /= np.linalg.norm(nh)
    if nh @ curl > 0:                   # fingers curl toward the palm: the nail side is the other way
        nh = -nh
    for f in (1, 2, 3, 4, 5):
        h3, t3 = bh_("finger%d-3" % f)
        d = (t3 - h3) / np.linalg.norm(t3 - h3)
        n = nh - d * (nh @ d)
        if f == 1:                      # thumb nail faces ~55 deg round from the back of the hand
            sx = np.cross(d, n)
            sx /= np.linalg.norm(sx)
            if sx @ (i0 - p0) < 0:
                sx = -sx
            n = n * math.cos(math.radians(55)) + sx * math.sin(math.radians(55))
        n /= np.linalg.norm(n)
        L_ = float(np.linalg.norm(t3 - h3))
        free = 0.016 if f != 1 else 0.012          # long coffin free edge past the fingertip
        rows = []
        for k, s_ in enumerate(np.linspace(0.38, 1.0, 6)):
            c = h3 + d * L_ * s_
            sp = _surf_along(c, n)
            rows.append((sp if sp is not None else c + n * 0.006) + n * 0.0009)
        last, prev = rows[-1], rows[-2]
        dd = (last - prev) / (np.linalg.norm(last - prev) + 1e-9)
        dd = dd * 0.6 + d * 0.4
        dd /= np.linalg.norm(dd)
        for k in range(1, 5):
            rows.append(last + dd * free * k / 4 - n * 0.0006 * (k / 4) ** 2)
        wb = 0.0088 if f != 1 else 0.0102
        if f == 5:
            wb = 0.0072
        vv, ff = [], []
        NR = len(rows)
        for k, c in enumerate(rows):
            t = k / (NR - 1)
            w = wb * (1.0 - 0.18 * t) if t < 0.55 else wb * (0.82 - 0.36 * (t - 0.55) / 0.45)   # coffin: taper to a flat tip
            sx = np.cross(n, dd if k >= 6 else d)
            sx /= np.linalg.norm(sx)
            for u in (-1.0, -0.5, 0.0, 0.5, 1.0):
                vv.append(tuple(c + sx * u * w / 2 + n * 0.0007 * (1 - u * u)))      # C-curve across the nail
            for u in (-1.0, 0.0, 1.0):
                vv.append(tuple(c + sx * u * w / 2 * 0.92 - n * 0.0007))
        st = 8
        for k in range(NR - 1):
            a0, b0 = k * st, (k + 1) * st
            for j in range(4):
                ff.append((a0 + j, a0 + j + 1, b0 + j + 1, b0 + j))
            for u0, u1 in ((5, 6), (6, 7)):
                ff.append((a0 + u1, a0 + u0, b0 + u0, b0 + u1))
            ff.append((a0, b0, b0 + 5, a0 + 5))
            ff.append((a0 + 4, a0 + 7, b0 + 7, b0 + 4))
        b0 = (NR - 1) * st
        ff.append((b0, b0 + 5, b0 + 6, b0 + 2, b0 + 1))
        ff.append((b0 + 2, b0 + 6, b0 + 7, b0 + 4, b0 + 3))
        ff.append((0, 1, 2, 6, 5))
        ff.append((2, 3, 4, 7, 6))
        NL.add(vv, ff)
        NAIL_BONE += ["finger%d-3.%s" % (f, side)] * len(vv)
    # silver rings: index + ring finger, proximal segment (V4 hand)
    for f in (2, 4):
        h1, t1 = bh_("finger%d-1" % f)
        d = (t1 - h1) / np.linalg.norm(t1 - h1)
        c = h1 + (t1 - h1) * 0.55
        n = nh - d * (nh @ d)
        n /= np.linalg.norm(n)
        sx = np.cross(d, n)
        rr = []
        for a in np.linspace(0, 2 * math.pi, 12, endpoint=False):
            dirv = n * math.cos(a) + sx * math.sin(a)
            sp = _surf_along(c, dirv, 0.02)
            rr.append(np.linalg.norm(sp - c) if sp is not None else 0.007)
        R0 = float(np.max(rr)) + 0.0009
        vv, ff = [], []
        NU, NV, rt = 24, 6, 0.0011
        for iu in range(NU):
            a = 2 * math.pi * iu / NU
            rad = n * math.cos(a) + sx * math.sin(a)
            for iv in range(NV):
                b = 2 * math.pi * iv / NV
                vv.append(tuple(c + rad * (R0 + rt * math.cos(b)) + d * rt * 1.6 * math.sin(b)))
        for iu in range(NU):
            for iv in range(NV):
                ff.append((iu * NV + iv, ((iu + 1) % NU) * NV + iv, ((iu + 1) % NU) * NV + (iv + 1) % NV, iu * NV + (iv + 1) % NV))
        RG.add(vv, ff)
        RING_BONE += ["finger%d-1.%s" % (f, side)] * len(vv)
NAILS = NL.obj("TAMMY_nails_coffin")
RINGS = RG.obj("TAMMY_rings_silver")
log("v3 hands: 10 coffin nails, 4 silver rings")


# ------------------------------------------------------------------ HAIR v2: simulated clump ribbons on bone chains (tools/rig/v2/hair_chains.py)
SHEET = SF.Sheet(REPO)
HL = dict(z_eye=FACE["z_eye"], z_chin=Z_CHIN, z_crown=FACE["z_crown"], z_brow=z_brow, z_sh=Z_SH, z_bust=Z_BUST,
          z_waist=Z_WAIST, z_hip=Z_HIP, sh_x=SH_X, face_hw=FACE["hw"], cy=cy_)
_h3_spec = _ilu.spec_from_file_location("hair_v1shape", os.path.join(REPO, "tools", "rig", "v3", "hair_v1shape.py"))
HV3 = _ilu.module_from_spec(_h3_spec)
_h3_spec.loader.exec_module(HV3)
_ffy = float(V[hmask & (np.abs(V[:, 0] - HC[0]) < 0.02), 1].min())
HAIR, HAIR_INFO, HTAG, HAIR_CLUMPS = HV3.build_hair(arm, body, [body, DRESS, CHOKER], HC, HCc, HR, FACE, HL, _ffy, log)
to_coll(HAIR)
arm["dg_hair"] = json.dumps({"chains": HAIR_INFO, "collider_collection": "TAMMY_HAIR_COLLIDERS", "wind": "TAMMY_wind",
                             "physics": "Wiggle 2 (third_party/blender-wiggle-2)", "shape": "v1 (tools/rig/v3/hair_v1shape.py)", "bake": "tools/rig/v3/render_v3_proofs.py bake_hair()"})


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


arm_mod(HAIR)
# dress + jewellery that rests on the skin: weights transferred from the body (nearest face, interpolated)
def transfer_skin(o):
    sel_only(o)
    dtw = o.modifiers.new("wt", "DATA_TRANSFER")
    dtw.object = body
    dtw.use_vert_data = True
    dtw.data_types_verts = {"VGROUP_WEIGHTS"}
    dtw.vert_mapping = "POLYINTERP_NEAREST"
    bpy.context.view_layer.update()
    bpy.ops.object.datalayout_transfer(modifier=dtw.name)
    bpy.ops.object.modifier_apply(modifier=dtw.name)
    for g in list(o.vertex_groups):
        if g.name.startswith("DG_"):
            o.vertex_groups.remove(g)
    arm_mod(o)


for o in (DRESS, CHOKER, SPIKES, HEART, CHEST_INK):
    transfer_skin(o)
weight_by(EARR, lambda i, p: [("head", 1.0)])
arm_mod(EARR)
weight_by(NAILS, lambda i, p: [(NAIL_BONE[i], 1.0)])
arm_mod(NAILS)
weight_by(RINGS, lambda i, p: [(RING_BONE[i], 1.0)])
arm_mod(RINGS)
body.parent = arm
to_coll(arm)
to_coll(body)
log("binding: hair/dress/chokers/earrings skinned to TAMMY_rig")


# ------------------------------------------------------------------ hair physics: Wiggle 2 spring bones + mesh colliders + wind
def collider_proxy(src, name, ratio):
    me = src.data.copy()
    o = bpy.data.objects.new(name, me)
    for g in src.vertex_groups:
        pass
    o.parent = arm
    o.matrix_parent_inverse = src.matrix_parent_inverse.copy()
    o.matrix_world = src.matrix_world.copy()
    for m in list(o.modifiers):
        o.modifiers.remove(m)
    dec = o.modifiers.new("DG_decimate", "DECIMATE")
    dec.ratio = ratio
    am = o.modifiers.new("Armature", "ARMATURE")
    am.object = arm
    o.display_type = "WIRE"
    o.hide_render = True
    return o


COLLIDERS = bpy.data.collections.new("TAMMY_HAIR_COLLIDERS")
COLL.children.link(COLLIDERS)
_cb = collider_proxy(body, "TAMMY_collider_body", 0.45)   # v3: 0.45 (was 0.25) = tighter fit, fewer elbow holes
# Only the closed body proxy collides: Wiggle's closest-point test snaps chains to the wrong side of an
# open mesh (the dress's neckline/hem edges made the hair flail). The dress is shrinkwrapped ~4 mm over
# the body, so the hair bones get +6 mm radius instead (hair_chains.setup_wiggle).
for src, o in ((body, _cb),):
    for g in src.vertex_groups:
        o.vertex_groups.new(name=g.name)
    COLLIDERS.objects.link(o)
COLLIDERS.hide_render = True
WIND = bpy.data.objects.new("TAMMY_wind", None)
to_coll(WIND)
sel_only(WIND)
bpy.ops.object.forcefield_toggle()
WIND.field.type = "WIND"
WIND.field.strength = 0.0            # calm by default; shots / the wind test key this
WIND.field.flow = 1.0
WIND.location = (0.0, -1.2, 1.25)
WIND.rotation_euler = (math.radians(-90), 0, 0)   # field +Z points toward +Y: blowing from her front to her back
WIND.parent = None
WIGGLE = HCH.load_wiggle(REPO)
HV3.setup_wiggle(arm, HAIR_INFO, COLLIDERS, WIND)
log("hair physics: Wiggle 2 on %d chains / %d bones, colliders %s, wind field %s"
    % (len(HAIR_INFO), sum(len(c["bones"]) for c in HAIR_INFO), [o.name for o in COLLIDERS.objects], WIND.name))
# S07 (Shonzo stop-hair-deforming / hook): Wiggle sim state defaults to all-zero in a
# fresh build (positions at the origin, zero matrix). The first frame change then tries
# to invert that singular matrix in update_matrix and aborts the whole sim, every
# frame — the hair can never follow the head. Initialise every chain bone to its rest
# state (rigid roots already hook the chains to the skull) BEFORE saving, so the file
# loads with a valid sim: positions at rest tail/head, zero velocity, rest matrix.
WIGGLE.build_list()
WIGGLE.reset_scene()
# reset_scene only touches bones in the sim list — the rigid scalp roots
# (wiggle_tail=False) are NOT listed, so their state stays all-zero. They never
# simulate, but a zero matrix in the file is a landmine for any later step that
# flips one to simulated. Reset EVERY hair bone to rest state, hook roots included.
for _pb in arm.pose.bones:
    if _pb.name.startswith("HAIR_"):
        WIGGLE.reset_bone(_pb)
bpy.context.scene.wiggle.lastframe = bpy.context.scene.frame_current
log("hair physics: Wiggle state reset to rest (S07: %d chains initialised, no zero matrices)"
    % len(HAIR_INFO))
# garment corrective: the knit can never sink into the skin in a pose (after the armature)
_sw = DRESS.modifiers.new("DG_fit_outside_body", "SHRINKWRAP")
_sw.target = _cb                     # the hull-free collider proxy (the body's inverted-hull outline must not be a target)
_sw.wrap_method = "NEAREST_SURFACEPOINT"
_sw.wrap_mode = "OUTSIDE"
_sw.offset = 0.0065                  # v3: was 4 mm; the decimated proxy sits inside the skin at the elbows (holes)


# hair normal proxy (smooth anime shading on the cap + bangs) and the highlight band
HAIR_PROXY = proxy_ellipsoid("TAMMY_hair_normal_proxy", Vector(HCc + np.array([0, 0.004, 0.006])), tuple(HR * 1.14), "head")
HV = vco(HAIR)
gH = HAIR.vertex_groups.new(name="DG_normal_from_proxy")
# v1 rule (restored): cap + bangs fully, the locks 60% down to the shoulders, so the hair reads as one
# lit anime volume with the shadow under it (v2's back went flat dark)
_hvw = np.clip((HV[:, 2] - Z_SH) / (Z_CHIN - Z_SH), 0, 1)
for i in np.where(_hvw > 0)[0]:
    gH.add([int(i)], float(_hvw[i]) * (1.0 if HTAG[i] in (1.0, 2.0) else 0.6), "REPLACE")
dth = HAIR.modifiers.new("DG_hair_normals_xrd", "DATA_TRANSFER")
dth.object = HAIR_PROXY
dth.use_loop_data = True
dth.data_types_loops = {"CUSTOM_NORMAL"}
dth.loop_mapping = "POLYINTERP_NEAREST"
dth.vertex_group = gH.name
# S05 (Shonzo 23:31 stop-bumpy): subdivision rounds the hair tubes (the "rounder part on the
# inside") — applied AFTER the Xrd normal transfer so the transferred normals stay smooth.
_sdh = HAIR.modifiers.new("DG_hair_subdiv", "SUBSURF")
_sdh.levels = 1
_sdh.render_levels = 1
theta_h = np.arctan2(HV[:, 0] - HCc[0], -(HV[:, 1] - HCc[1]))
hz = (HV[:, 2] - HCc[2]) / HR[2]
# K16 (Kumo hair gradient + highlights): the v1 band zigzagged 15x around the head with a hard
# edge, reading as a plastic headband across the bangs. Now a slow 3-lobe undulation with a
# soft squared falloff — a sheen, not a stripe.
band_c = 0.50 + 0.02 * np.sin(theta_h * 3.0)
_hl_d = np.abs(hz - band_c) / 0.09
hl = (np.clip(1.0 - _hl_d, 0, 1) ** 2 * (HV[:, 2] > Z_CHIN) * (np.abs(theta_h) < 2.4)).astype(np.float32)
hla = HAIR.data.color_attributes.new(name="hair_highlight", type="FLOAT_COLOR", domain="POINT")
hla.data.foreach_set("color", np.repeat(hl, 4))

# ------------------------------------------------------------------ materials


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
    # K16: per-strand tonal step (hair_strand attribute, 0.86-1.0 per back lock) so adjacent
    # tubes read as separate strands instead of one flat sheet. mix(fac, src, black) with
    # fac = 1 - shade scales src by the shade; shade 1.0 leaves the colour untouched.
    st = nt.n("ShaderNodeAttribute", attribute_name="hair_strand", attribute_type="GEOMETRY")
    src = nt.mix(nt.math("SUBTRACT", 1.0, st.outputs["Fac"]), src, nt.rgb((0, 0, 0)))
    at = nt.n("ShaderNodeAttribute", attribute_name="hair_highlight", attribute_type="GEOMETRY")
    col = nt.mix(at.outputs["Fac"], src, nt.rgb(COL["hair_highlight"]))
    t.links.new(col, em.inputs["Color"])


def add_knit(mat):
    """V4 cable knit, drawn as 2D line work: braided cables in columns, purl channels between them,
    vertical ribbing on the hem band / cuffs / folded collar (knit_rib = 1)."""
    t = mat.node_tree
    em = [n for n in t.nodes if n.type == "EMISSION"][0]
    src = em.inputs["Color"].links[0].from_socket
    nt = NT.__new__(NT)
    nt.t, nt.x = t, 0
    at = nt.n("ShaderNodeAttribute", attribute_name="knit_uv", attribute_type="GEOMETRY")
    rib = nt.n("ShaderNodeAttribute", attribute_name="knit_rib", attribute_type="GEOMETRY").outputs["Fac"]
    sep = nt.n("ShaderNodeSeparateXYZ")
    nt.l(at.outputs["Vector"], sep.inputs[0])
    U, Vv = sep.outputs[0], sep.outputs[1]
    colw = 0.052                                   # one cable column ~5 cm
    cx = nt.math("FRACT", nt.math("DIVIDE", U, colw))
    ph = nt.math("MULTIPLY", Vv, 2 * math.pi / 0.075)
    off = nt.math("MULTIPLY", nt.math("SINE", ph), 0.2)
    d1 = nt.math("ABSOLUTE", nt.math("SUBTRACT", nt.math("SUBTRACT", cx, 0.5), off))
    d2 = nt.math("ABSOLUTE", nt.math("ADD", nt.math("SUBTRACT", cx, 0.5), off))
    strand = nt.math("MAXIMUM", nt.math("LESS_THAN", d1, 0.045), nt.math("LESS_THAN", d2, 0.045))
    edge = nt.math("MAXIMUM", nt.math("LESS_THAN", cx, 0.05), nt.math("GREATER_THAN", cx, 0.95))
    cable = nt.math("MAXIMUM", strand, edge)
    ribl = nt.math("LESS_THAN", nt.math("FRACT", nt.math("DIVIDE", U, 0.011)), 0.28)
    line = nt.mix(nt.math("GREATER_THAN", rib, 0.5), cable, ribl)
    col = nt.mix(nt.math("MULTIPLY", line, 0.75), src, nt.rgb((0.30, 0.29, 0.33)))
    t.links.new(col, em.inputs["Color"])


MAT_HAIR = toon_extra("TAMMY_hair", COL["hair_lit"], COL["hair_shadow"], None, add_hair_highlight)
MAT_DRESS = toon_extra("TAMMY_dress_knit", COL["dress_lit"], COL["dress_shadow"], None, add_knit)
MAT_BLACK = toon_material("TAMMY_choker_black", (0.09, 0.08, 0.09), (0.03, 0.03, 0.035))
# v2: jewellery + leather from the Dream Girl material library (production/materials): banded HDRI
# reflection (CC0 Poly Haven) + toon spec band + rim glint for metal; UTS-style 3-colour leather; gem heart.
_ml_spec = _ilu.spec_from_file_location("dg_materials", os.path.join(REPO, "production", "materials", "dg_materials.py"))
DGM = _ilu.module_from_spec(_ml_spec)
_ml_spec.loader.exec_module(DGM)
MAT_METAL = DGM.make("TAMMY_metal_chrome", "chrome", light=arm)
MAT_SILVER = DGM.make("TAMMY_metal_silver", "silver", light=arm)
MAT_PINK = DGM.make("TAMMY_heart_gem_pink", "gem_pink", light=arm)
MAT_BLACK = DGM.make("TAMMY_choker_leather_black", "leather_black", light=arm)
MAT_INK = toon_material("TAMMY_tattoo_ink", (0.09, 0.08, 0.09), (0.05, 0.045, 0.05))
MAT_NAIL = toon_extra("TAMMY_nails_nude_pink", (0.96, 0.78, 0.80), (0.82, 0.60, 0.66), None, None)
# K18 (Kumo 9:37): the K13 outline read ~2px, close to anti-aliasing. The big silhouettes get
# +25% so the line reads as a clear cel outline; the small jewellery parts stay as-is.
for o, m, th in ((HAIR, MAT_HAIR, 0.0035), (DRESS, MAT_DRESS, 0.0031), (CHOKER, MAT_BLACK, 0.0012), (SPIKES, MAT_METAL, 0.0008),
                 (HEART, MAT_PINK, 0.0008), (EARR, MAT_SILVER, 0.0005), (CHEST_INK, MAT_INK, 0.0),
                 (NAILS, MAT_NAIL, 0.0005), (RINGS, MAT_SILVER, 0.0004)):
    o.data.materials.append(m)
    if th > 0:
        add_outline(o, th)
add_outline(body, 0.0030, 1)
# v3: no inverted hull INSIDE the face (eye sockets / nose / lips are concave: the hull poked through as a
# translucent skin film over the eyes). The face keeps its silhouette line at the cheeks/jaw only.
_VO = vco(body)
_fmv = np.zeros(len(_VO))
body.data.color_attributes["face_mask"].data.foreach_get("color", np.zeros(len(_VO) * 4)) if False else None
_fma = np.empty(len(_VO) * 4, np.float32)
body.data.color_attributes["face_mask"].data.foreach_get("color", _fma)
_fmv = _fma.reshape(-1, 4)[:, 0]
_xin = np.clip((FACE["hw"] * 0.42 - np.abs(_VO[:, 0] - HC[0])) / (FACE["hw"] * 0.12), 0, 1)
_zin = np.clip((_VO[:, 2] - (Z_CHIN + 0.012)) / 0.01, 0, 1)
_ow = 1.0 - np.clip(_fmv * 1.5, 0, 1) * _xin * _zin
_gO = body.vertex_groups.new(name="DG_outline_width")
for i, w in enumerate(_ow):
    _gO.add([i], float(w), "REPLACE")
body.modifiers["DG_outline_hull"].vertex_group = _gO.name
body.modifiers["DG_outline_hull"].thickness_vertex_group = 0.0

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
arm["dg_rig"] = "TAMMY_3D_ANIME v3"
arm["dg_build"] = json.dumps({"mouths": ATLAS["mouths"]["states"], "eyes": ATLAS["eyes"]["states"], "brows": ATLAS["brows"]["states"],
                              "rhubarb": ATLAS["mouths"]["rhubarb"], "face": FACE})

# ------------------------------------------------------------------ MODULAR LAYERS: body / wardrobe / hair / bare base / censor
# Swap-ready (owner t27u/t31u/t32u/t33u): one shared armature; every garment and hairstyle is its own
# collection + swap index on CTRL_master; garments carry their own weights (transfer from the body)
# plus a DG_fit_outside_body shrinkwrap corrective. The bare adult base (Tammy, 31) under the
# clothing is a separate, clearly labelled collection that is OFF by default; censor objects
# (steam / light bar / shadow shroud) are tied to rig controls.
for k, dv, lo, hi, desc in (
        ("dg_outfit", 1, 0, 9, "wardrobe swap: 0 = none (bare base), 1 = V4 cable-knit off-shoulder sweater dress set. More outfits: docs/TAMMY-3D-WARDROBE-INVENTORY.md"),
        ("dg_hair", 1, 0, 9, "hair swap: 0 = none, 1 = V4 cobalt sleek long (simulated)"),
        ("dg_bare_base", 0, 0, 1, "1 = show the bare adult base body regions when no outfit covers them (off by default)"),
        ("dg_censor", 1, 0, 3, "censor style when bare: 0 = off (deliberate reveal), 1 = steam, 2 = light bars, 3 = shadow shroud"),
        ("dg_cover_chest", 1, 0, 1, "censor region toggle: chest"),
        ("dg_cover_groin", 1, 0, 1, "censor region toggle: groin"),
        ("dg_cover_rear", 1, 0, 1, "censor region toggle: rear")):
    mst[k] = dv
    mst.id_properties_ui(k).update(min=lo, max=hi, soft_min=lo, soft_max=hi, description=desc)


def vis_driver(o, expr, props):
    for path in ("hide_render", "hide_viewport"):
        fc = o.driver_add(path)
        d = fc.driver
        d.type = "SCRIPTED"
        for p_ in props:
            v = d.variables.new()
            v.name = p_
            v.type = "SINGLE_PROP"
            v.targets[0].id_type, v.targets[0].id = "OBJECT", arm
            v.targets[0].data_path = 'pose.bones["CTRL_master"]["%s"]' % p_
        d.expression = "not (%s)" % expr


def layer(name, objs):
    c = bpy.data.collections.new(name)
    COLL.children.link(c)
    for o in objs:
        for u in list(o.users_collection):
            u.objects.unlink(o)
        c.objects.link(o)
    return c


# --- bare regions: the skin the V4 dress covers, split off the body into its own object/collection
_tlm = (W_A < 0.05) & (W_HEAD < 0.05)
_Vb = vco(body)
_reg = _tlm & (_Vb[:, 2] > Z_HEM + 0.035) & (_Vb[:, 2] < Z_TOP - 0.045)
sel_only(body)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_all(action="DESELECT")
bpy.ops.object.mode_set(mode="OBJECT")
for i, v in enumerate(body.data.vertices):
    v.select = bool(_reg[i])
for p_ in body.data.polygons:
    p_.select = all(_reg[i] for i in p_.vertices)
bpy.ops.object.mode_set(mode="EDIT")
bpy.ops.mesh.select_mode(type="FACE")
bpy.ops.mesh.separate(type="SELECTED")
bpy.ops.object.mode_set(mode="OBJECT")
BARE = [o for o in bpy.context.selected_objects if o != body][0]
BARE.name = "TAMMY_body_bare_regions__ADULT"
BARE.data.name = BARE.name
BARE["dg_note"] = "Tammy Fudo, adult (31) per docs/CAST.md. Bare base body of record: designs/tammy-basebody-OWNER-20261111.jpg. Off by default; see dg_bare_base / dg_censor."
log("bare base: %d verts split into %s (shown when dressed or when dg_bare_base = 1)" % (len(BARE.data.vertices), BARE.name))
vis_driver(BARE, "dg_outfit >= 1 or dg_bare_base", ["dg_outfit", "dg_bare_base"])
# --- censor objects (parented to the torso bones, never deform the body)
CENS = []
SHROUD_ALL = BARE.copy()
SHROUD_ALL.data = BARE.data.copy()
SHROUD_ALL.name = SHROUD_ALL.data.name = "TAMMY_censor_shroud_full_regions"
for m in list(SHROUD_ALL.modifiers):
    if m.type != "ARMATURE":
        SHROUD_ALL.modifiers.remove(m)
_dsp = SHROUD_ALL.modifiers.new("DG_offset", "DISPLACE")
_dsp.strength = 0.003
_dsp.mid_level = 0.0
bpy.context.scene.collection.objects.link(SHROUD_ALL)
CENS.append(SHROUD_ALL)
MAT_STEAM = bpy.data.materials.new("TAMMY_censor_steam")
_nt = NT(MAT_STEAM)
_tc = _nt.n("ShaderNodeTexCoord")
_gr = _nt.n("ShaderNodeTexGradient", gradient_type="SPHERICAL")
_mp = _nt.n("ShaderNodeMapping")
_mp.inputs["Scale"].default_value = (1.6, 1.6, 1.0)
_nt.l(_tc.outputs["Generated"], _mp.inputs["Vector"])
_mp.inputs["Location"].default_value = (-0.3, -0.3, 0)
_nt.l(_mp.outputs[0], _gr.inputs["Vector"])
_em = _nt.n("ShaderNodeEmission")
_em.inputs["Color"].default_value = (0.97, 0.95, 0.97, 1)
_tr = _nt.n("ShaderNodeBsdfTransparent")
_mx = _nt.n("ShaderNodeMixShader")
_nt.l(_gr.outputs["Fac"], _mx.inputs[0])
_nt.l(_tr.outputs[0], _mx.inputs[1])
_nt.l(_em.outputs[0], _mx.inputs[2])
_out = _nt.n("ShaderNodeOutputMaterial")
_nt.l(_mx.outputs[0], _out.inputs["Surface"])
MAT_STEAM.surface_render_method = "BLENDED"
MAT_BAR = bpy.data.materials.new("TAMMY_censor_lightbar")
_nt = NT(MAT_BAR)
_em = _nt.n("ShaderNodeEmission")
_em.inputs["Color"].default_value = (1, 1, 1, 1)
_em.inputs["Strength"].default_value = 1.0
_out = _nt.n("ShaderNodeOutputMaterial")
_nt.l(_em.outputs[0], _out.inputs["Surface"])
MAT_SHROUD = bpy.data.materials.new("TAMMY_censor_shadow_shroud")
_nt = NT(MAT_SHROUD)
_em = _nt.n("ShaderNodeEmission")
_em.inputs["Color"].default_value = (0.035, 0.03, 0.06, 1)
_out = _nt.n("ShaderNodeOutputMaterial")
_nt.l(_em.outputs[0], _out.inputs["Surface"])
_cy = float(np.median(_Vb[_tlm][:, 1]))
REGIONS = {
    "chest": (Z_BUST - 0.09, Z_BUST + 0.05, lambda p: p[1] < _cy, "spine02"),
    "groin": (Z_HEM - 0.02, Z_HIP + 0.03, lambda p: p[1] < _cy, "pelvis"),
    "rear": (Z_HEM - 0.02, Z_HIP + 0.10, lambda p: p[1] > _cy, "pelvis"),
}
for rg, (z0, z1, side_fn, bone) in REGIONS.items():
    m = _tlm & (_Vb[:, 2] > z0) & (_Vb[:, 2] < z1) & np.array([side_fn(p) for p in _Vb])
    pts = _Vb[m]
    if not len(pts):
        continue
    c = pts.mean(0)
    lo_, hi_ = pts.min(0), pts.max(0)
    front = rg != "rear"
    ys = lo_[1] - 0.03 if front else hi_[1] + 0.03
    w_, h_ = (hi_[0] - lo_[0]) * 1.05, (z1 - z0)
    # shadow shroud: a dark flat card wrapping the region (default when the bare base is off)
    sm = bpy.data.meshes.new("cen_shroud_" + rg)
    nx, nz = 10, 6
    vv = []
    for iz in range(nz + 1):
        for ix in range(nx + 1):
            x = lo_[0] - 0.01 + (w_ + 0.02) * ix / nx
            z = z0 + h_ * iz / nz
            org = Vector((x, ys + (0.5 if front else -0.5), z))
            hit = TL_BVH.ray_cast(org, Vector((0, 1 if front else -1, 0)), 1.0)
            y = (hit[0].y + (-0.014 if front else 0.014)) if hit[0] is not None else ys
            vv.append((x, y, z))
    ff = [(iz * (nx + 1) + ix, iz * (nx + 1) + ix + 1, (iz + 1) * (nx + 1) + ix + 1, (iz + 1) * (nx + 1) + ix) for iz in range(nz) for ix in range(nx)]
    sm.from_pydata(vv, [], ff)
    so = bpy.data.objects.new("TAMMY_censor_shroud_" + rg, sm)
    so.data.materials.append(MAT_SHROUD)
    # steam: three soft cards in front of the region
    st = bpy.data.meshes.new("cen_steam_" + rg)
    vv, ff = [], []
    for k_ in range(3):
        cx2, cz2 = c[0] + (k_ - 1) * w_ * 0.28, (z0 + z1) / 2 + (k_ % 2) * 0.02
        s2 = max(w_, h_) * 0.62
        yy = ys - 0.004 * k_ if front else ys + 0.004 * k_
        b0 = len(vv)
        vv += [(cx2 - s2, yy, cz2 - s2 * 0.7), (cx2 + s2, yy, cz2 - s2 * 0.7), (cx2 + s2, yy, cz2 + s2 * 0.7), (cx2 - s2, yy, cz2 + s2 * 0.7)]
        ff.append((b0, b0 + 1, b0 + 2, b0 + 3))
    st.from_pydata(vv, [], ff)
    st.uv_layers.new()
    sto = bpy.data.objects.new("TAMMY_censor_steam_" + rg, st)
    sto.data.materials.append(MAT_STEAM)
    # light bar: one bright horizontal bar over the region
    lb = bpy.data.meshes.new("cen_bar_" + rg)
    bh_ = h_ * 0.55
    zc_ = (z0 + z1) / 2
    lb.from_pydata([(lo_[0] - 0.03, ys, zc_ - bh_ / 2), (hi_[0] + 0.03, ys, zc_ - bh_ / 2), (hi_[0] + 0.03, ys, zc_ + bh_ / 2), (lo_[0] - 0.03, ys, zc_ + bh_ / 2)], [], [(0, 1, 2, 3)])
    lbo = bpy.data.objects.new("TAMMY_censor_lightbar_" + rg, lb)
    lbo.data.materials.append(MAT_BAR)
    cov = "dg_cover_" + rg
    vis_driver(so, "dg_outfit == 0 and %s and dg_bare_base and dg_censor == 3" % cov, ["dg_outfit", "dg_censor", "dg_bare_base", cov])
    vis_driver(sto, "dg_outfit == 0 and %s and dg_bare_base and dg_censor == 1" % cov, ["dg_outfit", "dg_censor", "dg_bare_base", cov])
    vis_driver(lbo, "dg_outfit == 0 and %s and dg_bare_base and dg_censor == 2" % cov, ["dg_outfit", "dg_censor", "dg_bare_base", cov])
    if bone not in arm.data.bones:
        bone = "spine05" if "spine05" in arm.data.bones else "root"
    for o in (so, sto, lbo):
        o.parent = arm
        o.parent_type = "BONE"
        o.parent_bone = bone
        mw = o.matrix_world.copy()
        bpy.context.scene.collection.objects.link(o)
        bpy.context.view_layer.update()
        o.matrix_world = Matrix.Identity(4)
        CENS.append(o)
SHROUD_ALL.data.materials.clear()
SHROUD_ALL.data.materials.append(MAT_SHROUD)
vis_driver(SHROUD_ALL, "dg_outfit == 0 and not dg_bare_base", ["dg_outfit", "dg_bare_base"])
# --- wardrobe / hair visibility from the swap controls
for o in (DRESS, CHOKER, SPIKES, HEART, EARR):
    vis_driver(o, "dg_outfit == 1", ["dg_outfit"])
vis_driver(HAIR, "dg_hair == 1", ["dg_hair"])
L_BODY = layer("TAMMY_BODY__base_always_on", [body, CHEST_INK, NAILS, RINGS])
L_BARE = layer("TAMMY_BASE_BODY_BARE__ADULT_off_by_default", [BARE])
L_V4 = layer("TAMMY_WARDROBE_01__V4_sweater_dress_set", [DRESS, CHOKER, SPIKES, HEART, EARR])
L_HAIR = layer("TAMMY_HAIR_01__V4_cobalt_sleek_sim", [HAIR])
L_CEN = layer("TAMMY_CENSOR__steam_lightbar_shroud", CENS)
arm["dg_layers"] = json.dumps({
    "body": L_BODY.name, "bare_base_adult": L_BARE.name,
    "wardrobe": {"1": L_V4.name}, "hair": {"1": L_HAIR.name}, "censor": L_CEN.name,
    "controls": ["dg_outfit", "dg_hair", "dg_bare_base", "dg_censor", "dg_cover_chest", "dg_cover_groin", "dg_cover_rear"],
    "add_a_garment": "build it on this rest pose, transfer weights from TAMMY_body, add Armature + DG_fit_outside_body (target TAMMY_collider_body), "
                     "put it in TAMMY_WARDROBE_<nn>__<name>, and drive hide_render/hide_viewport with 'dg_outfit == <nn>'"})
log("layers: body / bare base (off) / wardrobe V4 / hair V4 / censor (%d objects) with swap controls on CTRL_master" % len(CENS))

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
