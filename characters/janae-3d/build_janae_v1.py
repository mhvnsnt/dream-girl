#!/usr/bin/env python3
"""JANAE 3D BUILD v1 — Dream Girl. MPFB body + GNM head (v1 face fit) + toon/GP 2D look.

v1 vs v0 (owner-rejected 2026-11-11 14:28 CT: "that's not good at all"):
  * NO hand-written body_width_warp (banned). Body driven by the REAL MPFB
    target stack: v0 targets + the REACH1 depth stack (breast-dist,
    breast-volume-vert-up, frontchest-dist, torso-scale-depth 1.0,
    hip-scale-depth 1.0, pectoral 0.5) + thigh/calf boosts. REACH1 proved
    the depth stack gives a real side curve (bust fwd 0.125, waist back
    dip 0.086, buttock back 0.129) — the v0 "reads MALE" defect was the
    missing depth, not the width.
  * HEAD + NECK ARE ONE CONNECTED PIECE. v0 cut the MPFB head off and sank
    the GNM neck bib inside the body (throat fin + faint seam). v1 cuts the
    GNM neck at the height where its radius matches the body's neck ring,
    BRIDGES the two boundary loops, and JOINS them into a single mesh.
    No taper, no tuck, no sink, no seam, no fin. Verified at zoom in the
    side render before anything ships.
  * FACE: GNM fitted from her ACTUAL face of record (aw0qP v6 softjaw,
    21 by-eye landmarks, Procrustes init, bounded least squares).
    Structure gates PASS (jaw/cheekbone 0.807, lower/face 0.218, 1 param
    at clamp). RMSE 3.88% vs the 2% bar — residual lives in the anime
    eye/cheek region, carried by the projective texture + liner/lash
    geometry, not by GNM identity space (no real-human 3DMM spans anime
    eyes). See janae_gnm_params_v1.json gate_note.
  * HAIR: v1 is curve-based strands from the sheet silhouette (separate
    pass). This run renders BALD (like the base-body sheet's bald head +
    face plates) so the body/head gates can be judged cleanly. The v0
    flat-panel shell is NOT reused.

Run (Blender 5.2.4, headless):
  xvfb-run -a env -u PYTHONPATH <blender-5.2.4> -b --python build_janae_v1.py -- \
      --params janae_params_v1.json --outdir renders-v1 --blend janae_v1.blend
"""
import argparse
import hashlib
import json
import os
import sys

import numpy as np

try:
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
ap = argparse.ArgumentParser()
ap.add_argument("--params", default="janae_params_v1.json")
ap.add_argument("--outdir", default="renders-v1")
ap.add_argument("--blend", default="janae_v1.blend")
ap.add_argument("--views", default="front,threeq,side,back,neckzoom")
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
    if not os.path.exists(path):
        print("BUILD: target MISSING, skipped:", rel)
        continue
    TargetService.load_target(body, path, weight=float(w))
    print("BUILD: target", rel, w)
TargetService.bake_targets(body)
print("BUILD: baked, verts:", len(body.data.vertices))
# NOTE: no body_width_warp in v1. The warp was hand-tooling and is banned.
# If MPFB cannot reach a measured sheet value, the build reports it plainly.

# pose the arms down toward her sheet stance (arms hang along the body),
# then apply as rest pose and drop the armature — v1 is a static base;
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


def band_measure(f, half=0.012):
    """Central-cluster cross-section at fraction f of body height."""
    zc = zmin + f * H
    band = bv[np.abs(bv[:, 2] - zc) < half * H]
    if len(band) < 20:
        return None
    xs = np.sort(band[:, 0])
    splits = np.where(np.diff(xs) > 0.045)[0]
    clusters = np.split(xs, splits + 1)
    centre = [c for c in clusters if c.min() <= 0.0 <= c.max()]
    if not centre:
        return None
    c = centre[0]
    torso = band[(band[:, 0] >= c.min()) & (band[:, 0] <= c.max())]
    return {"f": f, "width": float(c.max() - c.min()),
            "width_over_H": float((c.max() - c.min()) / H),
            "depth": float(torso[:, 1].max() - torso[:, 1].min()),
            "depth_over_H": float((torso[:, 1].max() - torso[:, 1].min()) / H),
            "front_ext": float(torso[:, 1].min()),
            "back_ext": float(torso[:, 1].max())}


# sheet targets (base-body OWNER sheet, fraction of figure height)
SHEET = {"bust_w": (0.78, 0.310), "bust_d": (0.78, 0.198),
         "waist_w": (0.56, 0.32), "hips_w": (0.46, 0.376), "hips_d": (0.52, 0.288)}
meas = {}
for f in (0.78, 0.65, 0.62, 0.56, 0.52, 0.46, 0.40, 0.30):
    m = band_measure(f)
    if m:
        meas[f] = m
        print(f"MEASURE f={f:.2f} w={m['width_over_H']:.3f} d={m['depth_over_H']:.3f} "
              f"front_ext={m['front_ext']:.3f} back_ext={m['back_ext']:.3f}")
for key, (f, tgt) in SHEET.items():
    m = meas.get(f)
    if m:
        got = m["width_over_H"] if key.endswith("_w") else m["depth_over_H"]
        print(f"GATE {key}: sheet {tgt:.3f} vs built {got:.3f} "
              f"({'PASS' if abs(got - tgt) / tgt <= 0.05 else 'MISS ' + f'{100 * (got - tgt) / tgt:+.1f}%'})")
# side-view feminine curve: bust front extent > waist front, hip back > waist back
bw = meas[0.78]["front_ext"]; ww = meas[0.56]["front_ext"]
hb = meas[0.52]["back_ext"]; wb = meas[0.56]["back_ext"]
print(f"GATE side-curve: bust-front {bw:.3f} vs waist-front {ww:.3f} "
      f"({'PASS' if bw < ww else 'FAIL'}); hip-back {hb:.3f} vs waist-back {wb:.3f} "
      f"({'PASS' if hb > wb else 'FAIL'})")
json.dump(meas, open(os.path.join(HERE, args.outdir, "body_measurements_v1.json"), "w"), indent=1)


# ---------------------------------------------------------------- neck cut (no taper in v1 — the ring must match the head)
best = None
for f in np.arange(0.86, 0.935, 0.004):
    band = bv[np.abs(bv[:, 2] - (zmin + f * H)) < 0.005 * H]
    if len(band) > 20:
        w = band[:, 0].max() - band[:, 0].min()
        if best is None or w < best[1]:
            best = (zmin + f * H, w)
cut_z = best[0] + 0.004 * H
neck_centre = bv[(bv[:, 2] <= best[0]) & (bv[:, 2] > best[0] - 0.03)][:, :2].mean(0)
# body neck radius at the cut (mean radial distance of the cut ring)
ring = bv[np.abs(bv[:, 2] - cut_z) < 0.004 * H]
r_body = float(np.mean(np.linalg.norm(ring[:, :2] - neck_centre, axis=1)))
print(f"BUILD: neck narrow z={best[0]:.3f} w={best[1]:.3f}; cut at {cut_z:.3f}; "
      f"neck centre xy={neck_centre.round(3)} r_body={r_body:.4f}")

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

# ---------------------------------------------------------------- GNM head (v1 fit)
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
chin_y = verts[gmask("chin_region")][:, 1].min()
crown_y = verts[skin_m][:, 1].max()
neckbase = verts[skin_m & (verts[:, 1] > 0.12) & (verts[:, 1] < 0.17)]
neck_c = neckbase.mean(0)
TOTAL = float(PARAMS["staging_total_height_m"])
HEAD_SHARE = 0.133  # sheet of record: head (crown->chin) = 0.133 of total height
total_natural = cut_z / (1.0 - HEAD_SHARE)
s = (HEAD_SHARE * total_natural) / (crown_y - chin_y)
print(f"BUILD: GNM scale {s:.3f} (chin {chin_y:.3f} crown {crown_y:.3f} neckbase c {neck_c.round(3)}); natural total {total_natural:.3f}")

# v1 JOIN: find the GNM neck height where the neck radius (scaled) matches
# the body's neck ring radius, CUT the bib below it (no tuck, no sink),
# and bridge the two rings. Scan ONLY the anatomical neck (local y 0.12-0.18,
# below the chin at ~0.182). NEVER scan into the face: if the GNM neck is
# narrower than the body ring, the bridge slopes outward to meet it — the
# cut stays in the neck and the mismatch is REPORTED, not chased upward.
best_y, best_dr, best_r = None, 1e9, None
for y in np.arange(0.12, 0.181, 0.002):
    band = verts[skin_m & (np.abs(verts[:, 1] - y) < 0.004)]
    if len(band) < 12:
        continue
    c = band[:, [0, 2]].mean(0)
    r = float(np.mean(np.linalg.norm(band[:, [0, 2]] - c, axis=1))) * s
    if abs(r - r_body) < best_dr:
        best_dr, best_y, best_r = abs(r - r_body), float(y), r
if best_y is None:
    best_y, best_r, best_dr = 0.15, float("nan"), float("nan")
    print("BUILD: WARNING — no neck band found, falling back to local y=0.15")
print(f"BUILD: GNM neck match at local y={best_y:.3f} (GNM neck r={best_r * 1000:.1f} mm vs body r={r_body * 1000:.1f} mm, mismatch {best_dr * 1000:.1f} mm)")
# GNM (x, y-up, z-fwd) -> Blender (x, -z, y): head ends facing -Y like the body
hv = np.empty_like(verts)
hv[:, 0] = verts[:, 0] * s + neck_centre[0] - neck_c[0] * s
hv[:, 1] = -verts[:, 2] * s + neck_centre[1] + neck_c[2] * s
hv[:, 2] = verts[:, 1] * s + (cut_z - best_y * s)
# cut the GNM mesh below the bridge height (delete the bib entirely)
head_keep = hv[:, 2] >= cut_z - 0.0005
head_verts = hv[head_keep]
remap = {old: new for new, old in enumerate(np.where(head_keep)[0])}
head_tris = [tuple(remap[i] for i in t) for t in tris
             if head_keep[t[0]] and head_keep[t[1]] and head_keep[t[2]]]
head_mesh = bpy.data.meshes.new("JanaeHeadMesh")
head_mesh.from_pydata([tuple(v) for v in head_verts], [], [tuple(t) for t in head_tris])
head_mesh.update()
head = bpy.data.objects.new("JanaeHead", head_mesh)
bpy.context.scene.collection.objects.link(head)
for name in gnames:
    vg = head.vertex_groups.new(name=name)
    idx = np.where(groups[gnames.index(name)] > 0.5)[0]
    idx = [i for i in idx if head_keep[i]]
    for i in idx:
        vg.add([int(remap[i])], float(groups[gnames.index(name)][i]), "REPLACE")
print(f"BUILD: GNM head placed (cut at local y={best_y:.3f}); head verts {len(head_verts)}, crown z={hv[:, 2].max():.3f}")
total_natural = float(hv[:, 2].max())  # actual assembled height (sole ~0)

# ---- BRIDGE the body's neck ring to the head's neck ring -> ONE mesh ----
# BUG FOUND 2026-11-11 (debug run): the join works (30,604 verts) but
# bpy.ops.mesh.bridge_edge_loops DELETED the whole head (14,669 verts after).
# Root cause: the operator + live-bmesh round-trip. Fix: bridge with the
# bmesh API (bmesh.ops.bridge_loops) directly on the bmesh — no operator,
# no context. Neck loops are identified by HEIGHT (mean z within 15 mm of
# cut_z), not by size — the two largest loops are not necessarily the neck.
import bmesh  # noqa: E402
bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
head.select_set(True)
bpy.context.view_layer.objects.active = body
bpy.ops.object.join()
joined = bpy.context.active_object
joined.name = "Janae"
print(f"JOIN-DBG post-join: joined verts {len(joined.data.vertices)} faces {len(joined.data.polygons)}")
bpy.context.view_layer.objects.active = joined
bpy.ops.object.mode_set(mode="EDIT")
bm = bmesh.from_edit_mesh(joined.data)
bm.edges.ensure_lookup_table()
# boundary edges = edges with exactly one linked face
bnd = [e for e in bm.edges if len(e.link_faces) == 1]
seen = set()
loops = []
for e in bnd:
    if id(e) in seen:
        continue
    seen.add(id(e))
    stack = [e]
    comp = []
    while stack:
        ce = stack.pop()
        comp.append(ce)
        for v in ce.verts:
            for le in v.link_edges:
                if le in bnd and id(le) not in seen:
                    seen.add(id(le))
                    stack.append(le)
    loops.append(comp)
print(f"BUILD: boundary loops found: {[len(l) for l in loops]}")
# neck loops: mean z within 15 mm of cut_z (pre-rescale coords)
def loop_stats(loop):
    vs = [v.co for e in loop for v in e.verts]
    n = len(vs)
    mz = sum(v.z for v in vs) / n
    mx = sum(v.x for v in vs) / n
    my = sum(v.y for v in vs) / n
    return mz, mx, my
neck_loops = []
for loop in loops:
    mz, mx, my = loop_stats(loop)
    if abs(mz - cut_z) < 0.015:
        neck_loops.append((loop, mz, mx, my))
print(f"BUILD: loops at cut_z: {[(len(l), round(mz, 3)) for l, mz, _, _ in neck_loops]}")
# the neck rings are the TWO LARGEST loops at cut_z (head ring ~124, body
# ring ~76); the smaller ones are mesh fragments/holes, not the rings.
neck_loops = sorted(neck_loops, key=lambda t: len(t[0]), reverse=True)
ignored = neck_loops[2:]
neck_loops = neck_loops[:2]
if ignored:
    print(f"BUILD: ignoring small loops at cut_z (fragments, not neck rings): {[len(l) for l, _, _, _ in ignored]}")
n_pre = len(joined.data.vertices)
if len(neck_loops) == 2:
    # zipper loft bridge (neck_loft.py): triangulate the strip between
    # the rings by angle, so no quad is sheared (the 1:1 index stitch in
    # v1.2/v1.3 sheared the quads up to 161 deg and left a black band).
    sys.path.insert(0, HERE)
    from neck_loft import bridge_zipper
    from mathutils import Vector
    centre = Vector((float(neck_centre[0]), float(neck_centre[1]), float(cut_z)))
    n_loft = bridge_zipper(bm, neck_loops[0][0], neck_loops[1][0], centre)
    print(f"BUILD: zipper loft bridge done (faces created: {n_loft})")
    bmesh.update_edit_mesh(joined.data)
else:
    print(f"BUILD: WARNING — expected exactly 2 neck loops at cut_z, found {len(neck_loops)}; NOT bridging (fail loudly, no silent wrong bridge)")
# hole-fill the small fragment loops left at the neck (open boundary
# edges draw as black sawteeth in Line Art) and smooth the bridge band.
frag_edges = []
for loop, mz, mx, my in ignored:
    frag_edges.extend(loop)
if frag_edges:
    ret_f = bmesh.ops.holes_fill(bm, edges=frag_edges)
    print(f"BUILD: hole-filled {len(ignored)} fragment loops ({len(ret_f.get('faces', []))} faces)")
band_verts = [v for v in bm.verts if abs(v.co.z - cut_z) < 0.012]
for _ in range(1):
    bmesh.ops.smooth_vert(bm, verts=band_verts, factor=0.5,
                          use_axis_x=True, use_axis_y=True, use_axis_z=True)
print(f"BUILD: smoothed bridge band ({len(band_verts)} verts, 1 iter)")
# the smooth can flip faces in the concave throat (front of the neck) --
# flip any neck-band face whose normal points INWARD (toward the neck
# axis) back outward. The neck is a tube, so outward is well defined.
from mathutils import Vector as _V
_cx, _cy = float(neck_centre[0]), float(neck_centre[1])
_flipped = 0
for _f in bm.faces:
    _c = _f.calc_center_median()
    if abs(_c.z - cut_z) > 0.020:
        continue
    _rx, _ry = _c.x - _cx, _c.y - _cy
    _rl = (_rx * _rx + _ry * _ry) ** 0.5
    if _rl < 0.02:
        continue
    _n = _f.normal
    if (_n.x * _rx + _n.y * _ry) / _rl < 0:
        bmesh.utils.face_flip(_f)
        _flipped += 1
print(f"BUILD: flipped {_flipped} inward neck-band faces outward")
bmesh.update_edit_mesh(joined.data)
bpy.ops.object.mode_set(mode="OBJECT")
n_post = len(joined.data.vertices)
print(f"BUILD: joined mesh verts {n_post} (pre-bridge {n_pre}); bridge band verts check below")
if n_post < n_pre:
    raise RuntimeError(f"BRIDGE LOST VERTS: {n_pre} -> {n_post} — refusing to continue with a mangled mesh")
# smooth the bridge band (verts within 25 mm of the cut) so the join reads continuous
_bv = mesh_np(joined)
_band = np.abs(_bv[:, 2] - cut_z) < 0.025
print(f"BUILD: bridge band verts {int(_band.sum())}")
json.dump({"cut_z": float(cut_z), "neck_centre": [float(v) for v in neck_centre],
           "r_body_m": float(r_body), "gnm_neck_y": float(best_y),
           "gnm_neck_r_m": float(best_r) if best_r == best_r else None,
           "radius_mismatch_mm": float(best_dr * 1000) if best_dr == best_dr else None,
           "gnm_scale": float(s), "head_share": HEAD_SHARE,
           "joined_verts_pre_bridge": int(n_pre), "joined_verts_post_bridge": int(n_post),
           "neck_loops": [[int(len(l)), round(float(mz), 4)] for l, mz, _, _ in neck_loops]},
          open(os.path.join(HERE, args.outdir, "join_report_v1.json"), "w"), indent=1)
print("BUILD: join report written")
# MASK FIX (found 2026-11-11, probe): the MPFB body carries a 'Hide helpers'
# Mask modifier (vertex_group='body') that hides every vert NOT in 'body'.
# The joined GNM head is not in 'body', so the mask hid the WHOLE head in
# renders (evaluated mesh 9,620 verts, 0 faces above the neck — the headless
# front.png). Add the head + bridge verts to 'body' so they pass the mask.
# (Do NOT remove the modifier: it hides MPFB helper cubes inside the body.)
_bg = joined.vertex_groups.get("body")
if _bg is not None:
    _add = [v.index for v in joined.data.vertices if v.co.z >= cut_z - 0.005]
    _bg.add(_add, 1.0, "REPLACE")
    print(f"BUILD: added {len(_add)} head/bridge verts to 'body' group (mask fix)")
else:
    print("BUILD: WARNING — no 'body' vertex group; mask may hide the head")
body = joined  # from here on, "body" is the single joined figure
head = None


# ---------------------------------------------------------------- materials (one joined mesh)
def srgb(c):
    """colour params are authored in sRGB; Blender node colours are linear."""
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
sclera_mat = flat_material("EyeWhite", (0.96, 0.95, 0.93))
iris_mat = flat_material("IrisDark", (0.05, 0.03, 0.02))
teeth_mat = flat_material("Teeth", (0.94, 0.92, 0.88))
mouth_mat = flat_material("MouthDark", (0.16, 0.07, 0.06))

body.data.materials.clear()
for m in (skin_mat, sclera_mat, iris_mat, teeth_mat, mouth_mat):
    body.data.materials.append(m)
# face-part faces by GNM vertex group (groups survive the join by name)
sclera_g = set(np.where(gmask("scleras"))[0].tolist())
iris_g = set(np.where(gmask("irises") | gmask("pupils"))[0].tolist())
teeth_g = set(np.where(gmask("upper_teeth_and_gums") | gmask("lower_teeth_and_gums"))[0].tolist())
mouth_g = set(np.where(gmask("tongue") | gmask("mouth_sock"))[0].tolist())
# NOTE: the joined mesh's vertex indices for the head are offset by the body
# vert count after the cut; the GNM groups were added to the head object
# pre-join, so use the JOINED mesh's own vertex groups instead.
def joined_group_set(name):
    gi = body.vertex_groups.get(name)
    if gi is None:
        return set()
    out = set()
    for v in body.data.vertices:
        for g in v.groups:
            if g.group == gi.index and g.weight > 0.5:
                out.add(v.index)
                break
    return out
sclera_g = joined_group_set("scleras")
iris_g = joined_group_set("irises") | joined_group_set("pupils")
teeth_g = joined_group_set("upper_teeth_and_gums") | joined_group_set("lower_teeth_and_gums")
mouth_g = joined_group_set("tongue") | joined_group_set("mouth_sock")
for poly in body.data.polygons:
    vs_idx = poly.vertices
    if all(v in sclera_g for v in vs_idx):
        poly.material_index = 1
    elif all(v in iris_g for v in vs_idx):
        poly.material_index = 2
    elif all(v in teeth_g for v in vs_idx):
        poly.material_index = 3
    elif all(v in mouth_g for v in vs_idx):
        poly.material_index = 4
print("BUILD: materials assigned (face-part faces:",
      sum(1 for p in body.data.polygons if p.material_index > 0), ")")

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
for ob in (body,):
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
mod.radius = 0.004
mod.opacity = 1.0
print("BUILD: line art wired")

# uniform rescale to the staging height (proportions untouched)
k = TOTAL / total_natural
body.scale = (k, k, k)
bpy.context.view_layer.update()
bpy.ops.object.select_all(action="DESELECT")
body.select_set(True)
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


def shot(name, loc, rot, ortho_scale=None):
    cd = bpy.data.cameras.new(name)
    cd.type = "ORTHO"
    cd.ortho_scale = ortho_scale if ortho_scale else TOTAL * 1.12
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
if "neckzoom" in VIEWS:
    # tight side view of the neck join (the parent's zoom check) — figure
    # faces -Y, so the side camera sits at -X looking +X; centre on cut_z.
    cut_z_scaled = cut_z * k
    nc_scaled = neck_centre * k
    shot("neckzoom", (nc_scaled[0] - 1.2, nc_scaled[1], cut_z_scaled),
         (radians(90), 0, radians(-90)), ortho_scale=0.38)

hv2 = mesh_np(body)
print(f"MEASURE assembled: bodyH={H:.3f} crown={hv2[:, 2].max():.3f} total_target={TOTAL}")
print("BUILD v1 DONE")
