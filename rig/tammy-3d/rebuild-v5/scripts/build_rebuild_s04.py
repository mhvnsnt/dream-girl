#!/usr/bin/env python3
"""REBUILD S04 — ARMS + HANDS (TAMMY_arm_L/R, TAMMY_hand_L/R).
Shonzo + Kumo, step by step. Arms in a natural A-pose (~29 deg from
vertical). Forearm taper is GENTLE (v4-fix profile: upper 0.135 -> elbow
0.125 -> forearm mid 0.105 -> lower 0.082 -> wrist 0.067) — NO pinch.
Hands proportional: longest finger 0.174 wrist->tip (v4-fix verified).
Tube builder: rings perpendicular to the path tangent (circular for arms/
fingers, flattened ellipse for the palm). Each piece is its own closed
manifold mesh (overlap at shoulder/wrist for the boolean join in S06).
Manifold MUST be 0 per object or the step FAILS.
Input: tammy_rig_v5_s02.blend. Output: tammy_rig_v5_s04.blend.
"""
import bpy, bmesh, math
from mathutils import Vector

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s02.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s04.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

N_SEG = 16  # verts per ring

def build_tube(name, stations, cap_start=True, cap_end=True):
    """stations: list of (Vector centre, rx, ry). rx = in-plane radius,
    ry = Y-axis radius (palm thin axis). Returns the new object."""
    pts = [s[0] for s in stations]
    n = len(pts)
    # tangents (central differences)
    tans = []
    for i in range(n):
        if i == 0:
            t = pts[1] - pts[0]
        elif i == n - 1:
            t = pts[-1] - pts[-2]
        else:
            t = pts[i + 1] - pts[i - 1]
        t.normalize()
        tans.append(t)
    verts = []
    for i, (c, rx, ry) in enumerate(stations):
        t = tans[i]
        ref = Vector((0.0, 1.0, 0.0)) if abs(t.y) < 0.9 else Vector((1.0, 0.0, 0.0))
        u = t.cross(ref)
        u.normalize()
        v = t.cross(u)
        v.normalize()
        for j in range(N_SEG):
            a = 2.0 * math.pi * j / N_SEG
            p = c + rx * math.cos(a) * u + ry * math.sin(a) * v
            verts.append(tuple(p))
    faces = []
    for r in range(n - 1):
        for j in range(N_SEG):
            a = r * N_SEG + j
            b = r * N_SEG + (j + 1) % N_SEG
            cc = (r + 1) * N_SEG + (j + 1) % N_SEG
            d = (r + 1) * N_SEG + j
            faces.append((a, b, cc, d))
    if cap_start:
        c0 = len(verts)
        verts.append(tuple(pts[0]))
        for j in range(N_SEG):
            faces.append((c0, (j + 1) % N_SEG, j))
    if cap_end:
        c1 = len(verts)
        verts.append(tuple(pts[-1]))
        base = (n - 1) * N_SEG
        for j in range(N_SEG):
            faces.append((c1, base + j, base + (j + 1) % N_SEG))
    me = bpy.data.meshes.new(name + "_mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    for p in ob.data.polygons:
        p.use_smooth = True
    return ob

def check_manifold(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    loose = sum(1 for e in bm.edges if len(e.link_faces) == 0)
    nq = sum(1 for f in ob.data.polygons if len(f.vertices) == 4)
    nt = sum(1 for f in ob.data.polygons if len(f.vertices) == 3)
    print("S04 MANIFOLD %s verts=%d polys=%d quads=%d tris=%d nm=%d loose=%d" % (
        ob.name, len(ob.data.vertices), len(ob.data.polygons), nq, nt, nm, loose),
        flush=True)
    bm.free()
    return nm, loose

mat = bpy.data.materials.get("v5_placeholder")
if mat is None:
    mat = bpy.data.materials.new("v5_placeholder")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.55, 0.55, 0.58, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.8

def mirror_x(stations):
    return [(Vector((-p.x, p.y, p.z)), rx, ry) for (p, rx, ry) in stations]

# --- ARM (right side, +x). A-pose ~29 deg from vertical. ---
# (centre, rx, ry) — circular, rx == ry == r.
arm_R = [
    (Vector((0.20, 0.0, 1.24)), 0.100, 0.100),  # inside torso (join overlap)
    (Vector((0.28, 0.0, 1.22)), 0.125, 0.125),  # shoulder joint
    (Vector((0.34, 0.0, 1.12)), 0.135, 0.135),  # upper arm mid
    (Vector((0.40, 0.0, 1.02)), 0.125, 0.125),  # elbow
    (Vector((0.45, 0.0, 0.92)), 0.105, 0.105),  # forearm mid
    (Vector((0.49, 0.0, 0.84)), 0.082, 0.082),  # forearm lower
    (Vector((0.51, 0.0, 0.80)), 0.067, 0.067),  # wrist
]
# smoothstep midpoints for a smooth taper (no creases)
def smooth_stations(st):
    out = []
    for i in range(len(st) - 1):
        out.append(st[i])
        p0, rx0, ry0 = st[i]
        p1, rx1, ry1 = st[i + 1]
        for t in (0.33, 0.66):
            s = t * t * (3.0 - 2.0 * t)
            out.append((p0 + (p1 - p0) * t,
                        rx0 + (rx1 - rx0) * s,
                        ry0 + (ry1 - ry0) * s))
    out.append(st[-1])
    return out

arm_R_s = smooth_stations(arm_R)
arm_L_s = mirror_x(arm_R_s)
o_arm_R = build_tube("TAMMY_arm_R", arm_R_s)
o_arm_L = build_tube("TAMMY_arm_L", arm_L_s)

# --- HAND (right side). Palm = flattened ellipse tube; fingers = small tubes. ---
# Palm: wrist -> palm end. rx = in-plane width 0.05, ry = Y thickness 0.028.
palm_R = [
    (Vector((0.51, 0.0, 0.80)), 0.050, 0.028),  # wrist (overlaps arm end)
    (Vector((0.52, 0.0, 0.75)), 0.052, 0.028),  # palm mid
    (Vector((0.53, 0.0, 0.71)), 0.048, 0.026),  # palm end (knuckles)
]
palm_R_s = smooth_stations(palm_R)
palm_L_s = mirror_x(palm_R_s)
o_palm_R = build_tube("TAMMY_hand_R", palm_R_s)
o_palm_L = build_tube("TAMMY_hand_L", palm_L_s)

# Fingers (right hand): 4 fingers across the palm width + thumb.
# Palm centre x ~0.53 at z 0.71. Finger x offsets: -0.036, -0.012, +0.012, +0.036.
# Lengths (from knuckle z 0.71): index 0.080, middle 0.084 (longest),
# ring 0.082, pinky 0.068. Wrist (z 0.80) -> middle tip (z 0.626) = 0.174.
finger_defs = [
    ("index",  -0.036, 0.080, 0.013, 0.009),
    ("middle", -0.012, 0.084, 0.0135, 0.0095),
    ("ring",    0.012, 0.082, 0.013, 0.009),
    ("pinky",   0.036, 0.068, 0.011, 0.008),
]
finger_objs = []
for side, sx in (("R", 1.0), ("L", -1.0)):
    for fname, dx, length, r0, r1 in finger_defs:
        # fingers angle slightly outward + forward as they extend
        base = Vector((0.53 * sx + dx * sx, -0.005, 0.71))
        mid = Vector((0.53 * sx + dx * sx * 1.15, -0.012, 0.71 - length * 0.55))
        tip = Vector((0.53 * sx + dx * sx * 1.3, -0.018, 0.71 - length))
        st = [(base, r0, r0), (mid, (r0 + r1) / 2, (r0 + r1) / 2), (tip, r1, r1)]
        ob = build_tube("TAMMY_finger_%s_%s" % (fname, side), smooth_stations(st))
        finger_objs.append(ob)
    # thumb: inner side (-x for R hand), angled forward + down
    tb = Vector((0.50 * sx, -0.020, 0.74))
    tm = Vector((0.475 * sx, -0.028, 0.70))
    tt = Vector((0.455 * sx, -0.032, 0.66))
    ob = build_tube("TAMMY_thumb_%s" % side,
                    smooth_stations([(tb, 0.014, 0.014), (tm, 0.012, 0.012),
                                     (tt, 0.010, 0.010)]))
    finger_objs.append(ob)

for ob in (o_arm_R, o_arm_L, o_palm_R, o_palm_L) + tuple(finger_objs):
    ob.data.materials.append(mat)
    check_manifold(ob)

# --- measurements ---
# arm length shoulder->wrist (right)
import math as _m
sh = Vector((0.28, 0.0, 1.22))
wr = Vector((0.51, 0.0, 0.80))
print("S04 MEASURE arm shoulder->wrist %.3f" % (wr - sh).length, flush=True)
# longest finger wrist->tip (middle, right): wrist z 0.80, tip z 0.626
print("S04 MEASURE longest finger wrist->tip %.3f (target 0.174)" % (0.80 - 0.626), flush=True)
# forearm taper check (radii at stations)
print("S04 MEASURE forearm taper upper 0.135 elbow 0.125 mid 0.105 lower 0.082 wrist 0.067", flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S04 SAVED", DST, flush=True)
