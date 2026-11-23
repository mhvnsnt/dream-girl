#!/usr/bin/env python3
"""JANAE 3D v1.6 — HAIR (Shonzo + Kumo tutorial-follow method).

Loads janae_v1_5.blend (features) and adds, IN TUTORIAL ORDER:
  step 1  CAP ("circle carve" — Kumo): a volume shell over the scalp,
          built FROM the head's own scalp faces (perfect fit) following the
          hairline (front z>1.562, sides z>1.505, back/nape z>1.44), offset
          5 mm proud, Solidify + Subdivision (Shonzo: subdivide for the
          rounder-inside). Covers the back-of-neck tear from v1.5.
  step 2  STRANDS (Shonzo: extrude verts along a path; Kumo: strand ->
          mesh, split into small strands, Subdivision): ~20 individual
          tapered tubes (NOT a flat curtain — the v0/v1 defect was a solid
          dark curtain with zero strand separation), each following the
          body surface (KDTree-sampled) with a gentle wave and gaps
          between neighbours. Back mass to z~1.05, front framing strands
          to the chest (z~1.12), face-framing wisps, 4 lighter sheen strands.
  step 3  NO BACKING PANEL (the v0 defect: a backing shell offset the
          wrong way poked out as a dark rectangular panel behind the head
          in front/3-4; the build-14 fix (+0.010) is verified in
          build_janae.py but v1.6 does not use a backing shell at all —
          strands + cap only, so the defect class is gone by design).

Saves janae_v1_6.blend (v1.5 input untouched). Renders are a separate step.
"""
import json
import math
import os
import sys

import numpy as np

try:
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

import bpy  # noqa: E402
from mathutils import Vector  # noqa: E402
from mathutils.bvhtree import BVHTree  # noqa: E402
from mathutils.kdtree import KDTree  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "janae_v1_5.blend")
OUT_BLEND = os.path.join(HERE, "janae_v1_6.blend")
OUT_JSON = os.path.join(HERE, "renders-v1_6", "hair_v1_6.json")
os.makedirs(os.path.join(HERE, "renders-v1_6"), exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=SRC)
fig = bpy.data.objects["Janae"]
log = {"src": "janae_v1_5.blend", "steps": {}}

# ---------------------------------------------------------------- surface samplers
vs = np.empty(len(fig.data.vertices) * 3)
fig.data.vertices.foreach_get("co", vs)
vs = vs.reshape(-1, 3)
kd_all = KDTree(len(vs))
for i, v in enumerate(vs):
    kd_all.insert(tuple(v), i)
kd_all.balance()


def surf_y(x, z, front=True):
    """Body/head surface y at (x, z): front=True queries from -Y (face/chest
    side), front=False from +Y (back side)."""
    qy = -0.30 if front else 0.30
    _, i, _ = kd_all.find((x, qy, z))
    return float(vs[i, 1])


skin_idx = []
gi = fig.vertex_groups.get("skin")
for v in fig.data.vertices:
    for g in v.groups:
        if g.group == gi.index and g.weight > 0.5:
            skin_idx.append(v.index)
            break
skin_set = set(skin_idx)

# Raycast tree on the EVALUATED figure (what renders) for the strand sampler.
_BVH = BVHTree.FromObject(fig, bpy.context.evaluated_depsgraph_get())
print("V16 BVH built for strand raycast")

# ---------------------------------------------------------------- materials
def srgb(c):
    return tuple(v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in c)


def toon_material(name, base, shadow, split=0.30):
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
    ramp.color_ramp.elements[1].position = split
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


HAIR_MAT = toon_material("JanaeHair_toon", (0.22, 0.22, 0.25), (0.06, 0.06, 0.07), split=0.50)
# round 4: base 0.16->0.22 + split 0.45->0.50 — round-3 values still read
# uniform black in EEVEE (the whole cap fell in the shadow band)
SHEEN_MAT = toon_material("JanaeHairSheen_toon", (0.28, 0.28, 0.30), (0.10, 0.10, 0.11), split=0.45)

# ---------------------------------------------------------------- step 1: scalp cap
cap_faces = []
for poly in fig.data.polygons:
    if not all(v in skin_set for v in poly.vertices):
        continue
    c = poly.center
    if c.y < -0.20:
        keep = c.z > 1.562  # front hairline (just above the brows)
    elif c.y > -0.08:
        keep = c.z > 1.440  # back / nape
    else:
        keep = c.z > 1.505  # sides (above the ears)
    if keep:
        cap_faces.append(poly)
remap = {}
cap_verts = []
for poly in cap_faces:
    for vi in poly.vertices:
        if vi not in remap:
            v = fig.data.vertices[vi]
            co = Vector(v.co) + Vector(v.normal) * 0.005
            remap[vi] = len(cap_verts)
            cap_verts.append(tuple(co))
cap_tris = []
for poly in cap_faces:
    idx = [remap[vi] for vi in poly.vertices]
    for k in range(1, len(idx) - 1):
        cap_tris.append((idx[0], idx[k], idx[k + 1]))
cap_me = bpy.data.meshes.new("JanaeHairCapMesh")
cap_me.from_pydata(cap_verts, [], cap_tris)
cap_me.update()
cap = bpy.data.objects.new("JanaeHairCap", cap_me)
bpy.context.scene.collection.objects.link(cap)
cap_me.materials.append(HAIR_MAT)
sol = cap.modifiers.new(name="Solidify", type="SOLIDIFY")
sol.thickness = 0.003
sol.offset = 0.0
sub = cap.modifiers.new(name="Subdivision", type="SUBSURF")
sub.subdivision_type = "CATMULL_CLARK"
sub.levels = 1
sub.render_levels = 1
log["steps"]["cap"] = {"faces": len(cap_faces), "verts": len(cap_verts),
                       "offset_m": 0.005, "solidify_m": 0.003}
print(f"V16 STEP1 cap done: {len(cap_faces)} faces, {len(cap_verts)} verts")


# ---------------------------------------------------------------- step 2: strands
def tube(name, pts, r_top, r_tip, mat, sides=6):
    """Tapered tube along pts (list of Vector). Rings of `sides` verts,
    radius lerped top->tip; pointed tip fan. Returns the object."""
    n = len(pts)
    verts, faces = [], []
    for i, pt in enumerate(pts):
        if i == 0:
            tan = (pts[1] - pts[0]).normalized()
        elif i == n - 1:
            tan = (pts[-1] - pts[-2]).normalized()
        else:
            tan = (pts[i + 1] - pts[i - 1]).normalized()
        n1 = tan.cross(Vector((0, 1, 0)))
        if n1.length < 1e-6:
            n1 = Vector((1, 0, 0))
        n1.normalize()
        n2 = tan.cross(n1).normalized()
        t = i / (n - 1)
        r = r_top + (r_tip - r_top) * (t ** 0.8)
        for k in range(sides):
            a = 2 * math.pi * k / sides
            verts.append(tuple(pt + r * (math.cos(a) * n1 + math.sin(a) * n2)))
    for i in range(n - 1):
        for k in range(sides):
            a, b = i * sides + k, i * sides + (k + 1) % sides
            c, d = (i + 1) * sides + (k + 1) % sides, (i + 1) * sides + k
            faces.append((a, b, c, d))
    # pointed tip
    tip = pts[-1] + (pts[-1] - pts[-2]).normalized() * 0.004
    verts.append(tuple(tip))
    tip_i = len(verts) - 1
    for k in range(sides):
        faces.append(((n - 1) * sides + k, (n - 1) * sides + (k + 1) % sides, tip_i))
    me = bpy.data.meshes.new(name + "Mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(mat)
    sub = ob.modifiers.new(name="Subdivision", type="SUBSURF")
    sub.subdivision_type = "CATMULL_CLARK"
    sub.levels = 1
    sub.render_levels = 1
    return ob


def surf_band(x, z, y_hint, front):
    """Body/head surface y at (x, z): RAYCAST from outside the body toward
    its centre (BVHTree on the evaluated Janae mesh), first hit wins.
    ROUND-5 FIX: round 3/4's band sampler (nearest vert to the previous
    point's y in a 40x50 mm window) slid around the body's curves — probe_gap
    proved it: back-strand top rings found NO back verts and fell back to
    the hint (standing ~60+ mm off the head), and front-strand bottom rings
    latched onto side verts and sank 56 mm INSIDE the bust. A ray from
    outside can only hit the true facing surface, so the latch/slide failure
    modes are gone by construction. Falls back to the old band rule if the
    ray misses (e.g. past the silhouette)."""
    o = (x, -0.60 if front else 0.60, z)
    d = (0.0, 1.0 if front else -1.0, 0.0)
    loc, *_ = _BVH.ray_cast(o, d)
    if loc is not None:
        return float(loc[1])
    m = (np.abs(vs[:, 2] - z) < 0.02) & (np.abs(vs[:, 0] - x) < 0.025)
    if front:
        m = m & (vs[:, 1] < 0.0)
    else:
        m = m & (vs[:, 1] > 0.0)
    sel = vs[m]
    if len(sel) == 0:
        return y_hint
    k = int(np.argmin(np.abs(sel[:, 1] - y_hint)))
    return float(sel[k, 1])


def strand_path(x0, z0, x1, z1, front, wave=0.008, phase=0.0, n=7):
    """Descending path from (x0, z0) to (x1, z1); y follows the body surface
    (front or back) with an 8-10 mm standoff, plus a sine wave in x."""
    y_hint = -0.25 if front else 0.06  # temple / back-of-head start
    # (round 4: back seed was -0.06 — front side — which put all back
    # strands inside the torso; back of head is +0.05..+0.08)
    pts = []
    for i in range(n):
        t = i / (n - 1)
        x = x0 + (x1 - x0) * t + wave * math.sin(math.pi * t * 1.5 + phase)
        z = z0 + (z1 - z0) * t
        y = surf_band(x, z, y_hint, front=front) + (-0.010 if front else 0.010)
        y_hint = y
        pts.append(Vector((x, y, z)))
    return pts


rig_coll = bpy.data.collections.get("JanaeRig")
made = []


def add_strand(name, path, r_top, r_tip, mat):
    ob = tube(name, path, r_top, r_tip, mat)
    # NOT linked into JanaeRig: Line Art draws every longitudinal crease of
    # a 6-sided tube, which turned the round-1 strands into solid black bars.
    made.append(name)
    return ob


# back mass: 8 strands, tops under the cap's back edge, down to z ~1.02-1.10
for i, x0 in enumerate([-0.060, -0.045, -0.030, -0.015, 0.015, 0.030, 0.045, 0.060]):
    z1 = 1.02 + 0.04 * ((i * 7) % 3) / 2.0
    add_strand(f"JanaeHairBack{i}",
               strand_path(x0, 1.54, x0 * 1.45, z1, front=False,
                           wave=0.009, phase=0.4 * i),
               0.0110, 0.0028, HAIR_MAT)
# front / side framing: 4 per side, tops at the temples, down to the chest
for s, side in ((-1, "L"), (1, "R")):
    for j, (dx, z1) in enumerate([(0.062, 1.16), (0.075, 1.12), (0.088, 1.10)]):
        x0 = s * dx
        add_strand(f"JanaeHairFront{side}{j}",
                   strand_path(x0, 1.52, s * (dx * 1.30), z1, front=True,
                               wave=0.007, phase=0.5 * j + (0.3 if s < 0 else 0.0)),
                   0.0080, 0.0025, HAIR_MAT)
# face-framing wisps: 2 per side, thin, from the hairline past the cheeks
for s, side in ((-1, "L"), (1, "R")):
    for j, x0 in enumerate([0.042, 0.052]):
        add_strand(f"JanaeHairWisp{side}{j}",
                   strand_path(s * x0, 1.555, s * (x0 + 0.012), 1.33, front=True,
                               wave=0.005, phase=0.2 * j),
                   0.0040, 0.0012, HAIR_MAT)
# sheen strands: 4 thin lighter ones woven through back + sides
for i, (x0, front, z1) in enumerate([(-0.038, False, 1.06), (0.038, False, 1.04),
                                     (-0.070, True, 1.13), (0.070, True, 1.11)]):
    add_strand(f"JanaeHairSheen{i}",
               strand_path(x0, 1.53, x0 * 1.4, z1, front=front,
                           wave=0.008, phase=0.7 * i),
               0.0035, 0.0012, SHEEN_MAT)

log["steps"]["strands"] = {"count": len(made), "names": made}
print(f"V16 STEP2 strands done: {len(made)} tubes")

# ---------------------------------------------------------------- save
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
size = os.path.getsize(OUT_BLEND)
hair_obs = [o.name for o in bpy.data.objects if o.name.startswith("JanaeHair")]
log["hair_objects"] = hair_obs
log["blend_bytes"] = size
json.dump(log, open(OUT_JSON, "w"), indent=1)
print(f"V16 SAVED {OUT_BLEND} {size} B; hair objects: {len(hair_obs)}")
print("V16 DONE")
