#!/usr/bin/env python3
"""JANAE 3D v1.5 — FACIAL FEATURES (Shonzo + Kumo tutorial-follow method).

Loads the landed v1.4 blend (janae_v1.blend) and adds, IN SHONZO ORDER:
  step 0  neck repair (hole-fill the 66 open boundary edges at cut_z +
          flip the 29 inward neck-band faces — probe_v15.py found the v1.4
          zipper did NOT fully close the join)
  step 1  MOUTH (Shonzo: mouth EARLY, as the anchor) — full glossy lips,
          cupid's bow upper + fuller lower, gloss highlight
  step 2  NOSE — septum ring + nostril studs (aw0qP v6) + bridge studs (d45)
  step 3  EYES (Kumo: 12-vertex eye circle logic -> lid ribbons; Shonzo: eye
          loop + smooth) — extreme winged liner, lower lash line, upper/lower
          lash spikes. The liner/lash layer carries the anime eye size the
          GNM fit could not reach (see janae_gnm_params_v1.json gate_note)
  step 4  BROWS — arched, tapered ribbons above the eyes
  step 5  EARS — gold hoop earrings (aw0qP v6)

All feature placement is measured off the mesh itself (KDTree surface sampling
on the GNM skin group — probe_v15.py anchors), never eyeballed from the
tutorial's characters. Blender modeling only: ribbons / torus / sphere /
cone primitives + bmesh. NO PIL, NO hand-painting, NO AI Horde.

Saves janae_v1_5.blend (v1.4 input untouched). Renders are a separate step
(wb_v15.py) so the build survives an OOM render.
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
from mathutils.kdtree import KDTree  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "janae_v1_4b.blend")
OUT_BLEND = os.path.join(HERE, "janae_v1_5.blend")
OUT_JSON = os.path.join(HERE, "renders-v1_5", "features_v1_5.json")
os.makedirs(os.path.join(HERE, "renders-v1_5"), exist_ok=True)

bpy.ops.wm.open_mainfile(filepath=SRC)
fig = bpy.data.objects["Janae"]
log = {"src": "janae_v1_4b.blend (v1.4 rebuilt, resampled-ring zipper)", "steps": {}}

# ---------------------------------------------------------------- surface sampler
vs = np.empty(len(fig.data.vertices) * 3)
fig.data.vertices.foreach_get("co", vs)
vs = vs.reshape(-1, 3)
skin_idx = []
gi = fig.vertex_groups.get("skin")
for v in fig.data.vertices:
    for g in v.groups:
        if g.group == gi.index and g.weight > 0.5:
            skin_idx.append(v.index)
            break
skin_idx = np.array(skin_idx, dtype=int)
kd = KDTree(len(skin_idx))
for i, vi in enumerate(skin_idx):
    kd.insert(tuple(vs[vi]), i)
kd.balance()


def surf_y(x, z):
    """Front-surface y of the head skin at (x, z); face looks -Y."""
    _, i, _ = kd.find((x, -0.30, z))
    return float(vs[skin_idx[i], 1])


# ---------------------------------------------------------------- materials
def srgb(c):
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


LIP_MAT = toon_material("JanaeLip_toon", (0.72, 0.38, 0.40), (0.45, 0.18, 0.19))
GLOSS_MAT = flat_material("JanaeLipGloss", (0.88, 0.78, 0.75))  # round-3: pink-white, not pure white
BLACK_MAT = flat_material("JanaeLiner", (0.02, 0.02, 0.02))
BROW_MAT = flat_material("JanaeBrow", (0.09, 0.06, 0.05))
SILVER_MAT = flat_material("JanaeSilver", (0.88, 0.88, 0.90))
GOLD_MAT = flat_material("JanaeGold", (0.85, 0.62, 0.25))


def ribbon(name, xs, z_top_fn, z_bot_fn, y_off, mat, bulge_fn=None, plane_z=None):
    """Flat strip following the head surface: two rows of verts, quads between.
    xs must be ordered along the strip. y sits y_off in FRONT of the surface
    (face looks -Y, so front = more negative y). plane_z: if given, every
    vert in a column takes its y from the surface at (x, plane_z) — the
    ribbon then sits on ONE front plane instead of diving back where the
    surface recedes (the lower lip's bottom edge dived 19 mm into the chin
    in v1.5 round 1). Faces are wound so the mean normal points -Y
    (toward the camera); the ribbon builder in round 1 wound the R-side
    strips backwards (mean normal +Y)."""
    n = len(xs)
    verts = []
    for x in xs:
        zt, zb = z_top_fn(x), z_bot_fn(x)
        b = bulge_fn(x) if bulge_fn else 0.0
        yz = plane_z if plane_z is not None else None
        yt = surf_y(x, yz if yz is not None else zt) - y_off - b
        yb = surf_y(x, yz if yz is not None else zb) - y_off - b
        verts.append((x, yt, zt))
        verts.append((x, yb, zb))
    faces = []
    for i in range(n - 1):
        a, b, c, d = 2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1
        faces.append((a, b, c, d))
    me = bpy.data.meshes.new(name + "Mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    # winding fix: mean face normal must point -Y (toward the viewer)
    import numpy as _np
    ns = _np.array([tuple(p.normal) for p in me.polygons])
    if len(ns) and ns.mean(axis=0)[1] > 0:
        for p in me.polygons:
            p.flip()
        me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.scene.collection.objects.link(ob)
    me.materials.append(mat)
    return ob


# ---------------------------------------------------------------- step 0: neck repair
import bmesh  # noqa: E402

bpy.context.view_layer.objects.active = fig
bpy.ops.object.mode_set(mode="EDIT")
bm = bmesh.from_edit_mesh(fig.data)
bm.edges.ensure_lookup_table()
bnd = [e for e in bm.edges if len(e.link_faces) == 1]
near = [e for e in bnd if abs(sum(v.co.z for v in e.verts) / 2 - 1.404) < 0.03]
# ---------------------------------------------------------------- step 0: neck patch
# The base blend (rebuilt v1.4, build_janae_v1.py with the resampled-ring
# zipper) still shows a black scribble at the join in the neckzoom. The
# cause is now pinned (probe_skew.py): TWO REAL HOLES in the neck wall
# below the cut — a 38-edge hole at the front throat (z 1.378-1.392) and a
# 12-edge hole at the back (z 1.375-1.382) — plus dangling singles. Their
# boundary edges are what Line Art draws black. The long-edge "skewed
# faces" metric was a red herring (those are shoulder faces, r>100 mm).
# Fix: TRIANGLE-fill each hole loop (a single ngon chords across the
# curved wall and shades flat/dark; triangles follow the loop), then flip
# inward faces. The 23 mm radius step (GNM neck 79 mm vs body 56 mm)
# remains a visible ledge — that needs a dedicated neck lane (narrower
# GNM neck scale or a taller loft), NOT more patching here.
import bmesh  # noqa: E402

NC = (0.0, -0.119)  # neck axis (scaled)
bpy.context.view_layer.objects.active = fig
bpy.ops.object.mode_set(mode="EDIT")
bm = bmesh.from_edit_mesh(fig.data)
bm.edges.ensure_lookup_table()
bnd = [e for e in bm.edges if len(e.link_faces) == 1
       and abs(sum(v.co.z for v in e.verts) / 2 - 1.404) < 0.035]
# connected components of the near-neck boundary edges
seen = set()
loops = []
for e in bnd:
    if id(e) in seen:
        continue
    seen.add(id(e))
    stack, comp = [e], []
    while stack:
        ce = stack.pop()
        comp.append(ce)
        for v in ce.verts:
            for le in v.link_edges:
                if le in bnd and id(le) not in seen:
                    seen.add(id(le))
                    stack.append(le)
    loops.append(comp)
n_tri, n_ngon = 0, 0


def _fan_fill(bm, comp):
    """Fill one boundary loop with a centroid fan (proven in probe_filltest:
    triangle_fill silently fails on the wide thin back loop, and holes_fill
    returns 0 there too). Returns the number of faces created.
    Leaf-prunes first: a component can carry dangling single-edge spurs
    (degree-1 verts) attached to the real cycle — the 12-edge back loop
    arrives as a 14-edge component and the plain walk fails on its junction."""
    adj = {}
    for e in comp:
        a, b = e.verts[0], e.verts[1]
        adj.setdefault(a, []).append(b)
        adj.setdefault(b, []).append(a)
    changed = True
    while changed:
        changed = False
        for v, ns in list(adj.items()):
            if len(ns) == 1:
                w = ns[0]
                adj[w].remove(v)
                del adj[v]
                changed = True
    comp = [e for e in comp
            if e.verts[0] in adj and e.verts[1] in adj]
    if len(comp) < 3:
        return 0
    start_v = comp[0].verts[0]
    order = [start_v]
    prev, cur = None, start_v
    while True:
        nxts = [v for v in adj[cur] if v is not prev]
        if not nxts:
            return 0
        nxt = nxts[0]
        if nxt is start_v:
            break
        order.append(nxt)
        prev, cur = cur, nxt
        if len(order) > len(comp) + 2:
            return 0
    if len(order) < 3:
        return 0
    from mathutils import Vector as _V
    cen = _V((0, 0, 0))
    for v in order:
        cen += v.co
    cen /= len(order)
    cv = bm.verts.new(cen)
    made = []
    for i in range(len(order)):
        try:
            made.append(bm.faces.new((cv, order[i], order[(i + 1) % len(order)])))
        except ValueError:
            pass
    # orient outward: fan normal vs the loop centroid's radial direction
    if made:
        import numpy as _np
        ns = _np.array([tuple(f.normal) for f in made])
        mn = ns.mean(axis=0)
        rx, ry = cen.x - NC[0], cen.y - NC[1]
        if (mn[0] * rx + mn[1] * ry) < 0:
            for f in made:
                bmesh.utils.face_flip(f)
    return len(made)


for comp in loops:
    if len(comp) >= 3:
        n_tri += _fan_fill(bm, comp)
flipped = 0
for f in bm.faces:
    c = f.calc_center_median()
    if abs(c.z - 1.404) > 0.02:
        continue
    rx, ry = c.x - NC[0], c.y - NC[1]
    rl = (rx * rx + ry * ry) ** 0.5
    if rl < 0.02:
        continue
    if (f.normal.x * rx + f.normal.y * ry) / rl < 0:
        bmesh.utils.face_flip(f)
        flipped += 1
bmesh.update_edit_mesh(fig.data)
bpy.ops.object.mode_set(mode="OBJECT")
log["steps"]["neck_repair"] = {"hole_loops": [len(c) for c in loops],
                               "fan_faces": n_tri, "ngon_faces": n_ngon,
                               "inward_flipped": flipped}
print(f"V15 STEP0 neck patch: loops {[len(c) for c in loops]} -> {n_tri} fan faces, "
      f"flipped {flipped}")

# ---------------------------------------------------------------- step 1: MOUTH (anchor)
MZ = 1.4862  # mouth line z (mouth_sock centre)
HW = 0.046   # mouth half-width
xs = list(np.linspace(-HW, HW, 25))


def cupid(x):
    return 0.0100 * (1 - (x / HW) ** 2) ** 0.8 - 0.0028 * math.exp(-(x / 0.007) ** 2)


upper = ribbon("JanaeLipsUpper", xs,
               lambda x: MZ + cupid(x), lambda x: MZ + 0.0006, 0.0022, LIP_MAT,
               plane_z=MZ)
lower = ribbon("JanaeLipsLower", xs,
               lambda x: MZ - 0.0006,
               lambda x: MZ - 0.0140 * (1 - (x / HW) ** 2) ** 0.8,
               0.0022, LIP_MAT,
               bulge_fn=lambda x: 0.0012 * (1 - (x / HW) ** 2),
               plane_z=MZ)
gloss = ribbon("JanaeLipGloss", list(np.linspace(-0.008, 0.008, 7)),
               lambda x: MZ - 0.0075, lambda x: MZ - 0.0100, 0.0025, GLOSS_MAT,  # round-3: narrower + thinner
               plane_z=MZ)
log["steps"]["mouth"] = {"mouth_z": MZ, "half_width": HW,
                         "verts": len(upper.data.vertices) + len(lower.data.vertices)}
print("V15 STEP1 mouth done: upper+lower lips + gloss")

# ---------------------------------------------------------------- step 2: NOSE
bpy.ops.mesh.primitive_torus_add(major_radius=0.0038, minor_radius=0.0007,
                                 major_segments=24, minor_segments=8,
                                 location=(0, -0.2835, 1.4965),
                                 rotation=(0, math.radians(90), 0))
septum = bpy.context.active_object
septum.name = "JanaeSeptumRing"
septum.data.materials.append(SILVER_MAT)


def stud(name, x, z, r):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, segments=12, ring_count=8,
                                         location=(x, surf_y(x, z) - 0.0003, z))
    ob = bpy.context.active_object
    ob.name = name
    ob.data.materials.append(SILVER_MAT)
    return ob


stud("JanaeNostrilStudL", -0.0135, 1.4945, 0.0013)
stud("JanaeNostrilStudR", 0.0135, 1.4945, 0.0013)
stud("JanaeBridgeStudL", -0.005, 1.5245, 0.0011)
stud("JanaeBridgeStudR", 0.005, 1.5245, 0.0011)
log["steps"]["nose"] = {"septum_ring": "torus r=0.0038 at (0,-0.2835,1.4965)",
                        "nostril_studs": 2, "bridge_studs": 2}
print("V15 STEP2 nose done: septum ring + 2 nostril + 2 bridge studs")

# ---------------------------------------------------------------- step 3: EYES
XC = 0.0345  # iris centre |x|
ZC = 1.5411  # eye line z


def lid_z(x, s):
    return 1.5565 + 0.0025 * math.cos(math.pi * (x - s * XC) / 0.044)


for s, side in ((-1, "L"), (1, "R")):
    # winged liner: lid ribbon + flicked wing tip
    xs_lid = list(np.linspace(s * 0.014, s * 0.054, 17))
    xs_wing = [s * 0.058, s * 0.062, s * 0.066, s * 0.070]
    xs_all = xs_lid + xs_wing

    def z_top(x, s=s):
        if abs(x) <= 0.054:
            return lid_z(x, s)
        t = (abs(x) - 0.054) / 0.016  # 0..1 along the wing
        return 1.556 + 0.0065 * t

    def z_bot(x, s=s):
        if abs(x) <= 0.054:
            thick = 0.0032 + 0.0016 * (abs(x) - 0.014) / 0.040
            return z_top(x, s) - thick
        t = (abs(x) - 0.054) / 0.016
        return z_top(x, s) - 0.0048 * (1 - t) - 0.0004

    ribbon(f"JanaeLiner{side}", xs_all, z_top, z_bot, 0.0018, BLACK_MAT)
    # lower lash line
    xs_low = list(np.linspace(s * 0.018, s * 0.050, 13))
    ribbon(f"JanaeLowerLash{side}", xs_low,
           lambda x, s=s: 1.5305 - 0.0015 * math.cos(math.pi * (x - s * XC) / 0.040),
           lambda x, s=s: 1.5305 - 0.0015 * math.cos(math.pi * (x - s * XC) / 0.040) - 0.0012,
           0.0018, BLACK_MAT)
    # lash spikes: upper 6 (longer toward the outer corner), lower 4
    lash_obs = []
    for i, fx in enumerate(np.linspace(-0.016, 0.016, 6)):
        x = s * XC + fx
        z = lid_z(x, s) + 0.001
        length = 0.007 + 0.004 * (i / 5.0)
        direction = Vector((s * (0.30 + 0.25 * (i / 5.0)), -0.25, 0.86)).normalized()
        _base = Vector((x, surf_y(x, z) - 0.001, z))
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.0011, radius2=0.0001,
                                        depth=length,
                                        location=tuple(_base + direction * (length / 2)))
        ob = bpy.context.active_object
        ob.rotation_mode = "QUATERNION"
        ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(direction)
        ob.data.materials.append(BLACK_MAT)
        lash_obs.append(ob)
    for i, fx in enumerate(np.linspace(-0.012, 0.012, 4)):
        x = s * XC + fx
        z = 1.5295 - 0.001
        length = 0.004
        direction = Vector((s * 0.30, -0.15, -0.94)).normalized()
        _base = Vector((x, surf_y(x, z) - 0.001, z))
        bpy.ops.mesh.primitive_cone_add(vertices=6, radius1=0.0009, radius2=0.0001,
                                        depth=length,
                                        location=tuple(_base + direction * (length / 2)))
        ob = bpy.context.active_object
        ob.rotation_mode = "QUATERNION"
        ob.rotation_quaternion = Vector((0, 0, 1)).rotation_difference(direction)
        ob.data.materials.append(BLACK_MAT)
        lash_obs.append(ob)
    bpy.ops.object.select_all(action="DESELECT")
    for ob in lash_obs:
        ob.select_set(True)
    bpy.context.view_layer.objects.active = lash_obs[0]
    bpy.ops.object.join()
    bpy.context.active_object.name = f"JanaeLashes{side}"
    print(f"V15 STEP3 eye {side} done: winged liner + lower lash line + 10 lash spikes")

log["steps"]["eyes"] = {"liner": "winged, tip x=+/-0.070 z=1.5625",
                        "lashes_per_eye": 10, "eye_centre_z": ZC}

# ---------------------------------------------------------------- step 4: BROWS
for s, side in ((-1, "L"), (1, "R")):
    xs_b = list(np.linspace(s * 0.010, s * 0.058, 21))

    def brow_z(x, s=s):
        t = (abs(x) - 0.010) / 0.048
        return 1.5735 + 0.0045 * math.sin(math.pi * t) - 0.0015 * t * t

    def brow_w(x, s=s):
        t = (abs(x) - 0.010) / 0.048
        return 0.0055 - 0.0035 * t

    ribbon(f"JanaeBrow{side}", xs_b,
           lambda x: brow_z(x) + brow_w(x) / 2,
           lambda x: brow_z(x) - brow_w(x) / 2,
           0.0018, BROW_MAT)
log["steps"]["brows"] = {"arch_z": "1.5735-1.578", "width": "0.0055 -> 0.002"}
print("V15 STEP4 brows done")

# ---------------------------------------------------------------- step 5: gold hoops
for s, side in ((-1, "L"), (1, "R")):
    bpy.ops.mesh.primitive_torus_add(major_radius=0.0075, minor_radius=0.0011,
                                     major_segments=24, minor_segments=8,
                                     location=(s * 0.0865, -0.1500, 1.5200),
                                     rotation=(math.radians(90), 0, 0))
    ob = bpy.context.active_object
    ob.name = f"JanaeHoop{side}"
    ob.data.materials.append(GOLD_MAT)
log["steps"]["hoops"] = {"torus_r": 0.0075, "at": "(+/-0.0865,-0.1500,1.5200)"}
print("V15 STEP5 hoops done")

# ---------------------------------------------------------------- save
bpy.ops.wm.save_as_mainfile(filepath=OUT_BLEND)
size = os.path.getsize(OUT_BLEND)
feat = [o.name for o in bpy.data.objects if o.name.startswith("Janae") and o.name != "Janae"]
log["feature_objects"] = feat
log["blend_bytes"] = size
json.dump(log, open(OUT_JSON, "w"), indent=1)
print(f"V15 SAVED {OUT_BLEND} {size} B; feature objects: {len(feat)}")
print("V15 DONE")
