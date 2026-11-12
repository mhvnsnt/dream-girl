#!/usr/bin/env python3
"""REBUILD S05 — LEGS + FEET (TAMMY_leg_L/R, TAMMY_foot_L/R).
Shonzo + Kumo, step by step. The S01 body was a single tube for the legs;
S05 splits it: the torso is TRUNCATED at the hips (z 0.80, capped) and two
separate leg tubes run hip -> thigh -> knee -> calf -> ankle, plus a foot
tube (ankle -> heel -> toe) per side. Legs overlap the torso at the hips
for the boolean join in S06. Each piece is its own closed manifold mesh.
Manifold MUST be 0 per object or the step FAILS.
Input: tammy_rig_v5_s04.blend. Output: tammy_rig_v5_s05.blend.
"""
import bpy, bmesh, math
from mathutils import Vector

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s04.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s05.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

N_SEG = 16

def build_tube(name, stations, cap_start=True, cap_end=True):
    pts = [s[0] for s in stations]
    n = len(pts)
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

def check_manifold(ob):
    bm = bmesh.new()
    bm.from_mesh(ob.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    loose = sum(1 for e in bm.edges if len(e.link_faces) == 0)
    nq = sum(1 for f in ob.data.polygons if len(f.vertices) == 4)
    nt = sum(1 for f in ob.data.polygons if len(f.vertices) == 3)
    print("S05 MANIFOLD %s verts=%d polys=%d quads=%d tris=%d nm=%d loose=%d" % (
        ob.name, len(ob.data.vertices), len(ob.data.polygons), nq, nt, nm, loose),
        flush=True)
    bm.free()
    return nm, loose

mat = bpy.data.materials.get("v5_placeholder")

# --- 1. Rebuild the torso TRUNCATED at the hips (z 0.80), capped. ---
old_body = bpy.data.objects.get("TAMMY_body_v5")
if old_body is not None:
    bpy.data.objects.remove(old_body, do_unlink=True)
    print("S05 removed old single-tube body", flush=True)

# Same S01 rings, extended below the hips with a taper into the crotch
# (rx 0.25 -> 0.20 -> 0.13) and closed with a POINT cap at z 0.70 — the
# crotch point, hidden between the thighs. No flat disc, so no shelf.
rings = [
    (0.72, 0.13, 0.09), (0.76, 0.20, 0.14),
    (0.80, 0.25, 0.175), (0.90, 0.25, 0.175), (0.95, 0.19, 0.135),
    (1.02, 0.20, 0.14), (1.08, 0.23, 0.16), (1.15, 0.26, 0.175),
    (1.20, 0.28, 0.19), (1.25, 0.294, 0.20), (1.30, 0.12, 0.09),
    (1.35, 0.075, 0.06),
]
NVERT = 24
verts = []
for (z, rx, ry) in rings:
    for j in range(NVERT):
        a = 2.0 * math.pi * j / NVERT
        x = rx * math.cos(a)
        y = ry * math.sin(a)
        verts.append((x, y, z))
faces = []
for r in range(len(rings) - 1):
    for j in range(NVERT):
        a = r * NVERT + j
        b = r * NVERT + (j + 1) % NVERT
        c = (r + 1) * NVERT + (j + 1) % NVERT
        d = (r + 1) * NVERT + j
        faces.append((a, b, c, d))
# top cap (neck) fan — (centre, j, j+1) gives the outward +z normal
c_top = len(verts)
verts.append((0.0, 0.0, rings[-1][0]))
base = (len(rings) - 1) * NVERT
for j in range(NVERT):
    faces.append((c_top, base + j, base + (j + 1) % NVERT))
# bottom cap: POINT at the crotch (0, 0, 0.70), fanned from the z 0.72 ring.
# Forms the crotch V, hidden between the thighs — no flat disc, no shelf.
c_bot = len(verts)
verts.append((0.0, 0.0, 0.70))
for j in range(NVERT):
    faces.append((c_bot, (j + 1) % NVERT, j))
me = bpy.data.meshes.new("TAMMY_body_v5_mesh")
me.from_pydata(verts, [], faces)
me.update()
body = bpy.data.objects.new("TAMMY_body_v5", me)
bpy.context.collection.objects.link(body)
for p in body.data.polygons:
    p.use_smooth = True
body.data.materials.append(mat)
check_manifold(body)

# --- 2. Legs (right side, +x). Hip -> thigh -> knee -> calf -> ankle. ---
# Centres at x 0.12; thigh r 0.115, knee 0.085, calf bulge 0.095, ankle 0.055.
leg_R = [
    (Vector((0.12, 0.0, 0.82)), 0.115, 0.115),  # hip (inside torso overlap)
    (Vector((0.12, 0.0, 0.62)), 0.105, 0.105),  # thigh mid
    (Vector((0.12, 0.0, 0.45)), 0.085, 0.085),  # knee
    (Vector((0.12, 0.0, 0.30)), 0.095, 0.095),  # calf bulge
    (Vector((0.12, 0.0, 0.12)), 0.055, 0.055),  # ankle
]
def mirror_x(stations):
    return [(Vector((-p.x, p.y, p.z)), rx, ry) for (p, rx, ry) in stations]

o_leg_R = build_tube("TAMMY_leg_R", smooth_stations(leg_R))
o_leg_L = build_tube("TAMMY_leg_L", smooth_stations(mirror_x(leg_R)))

# --- 3. Feet (right side). Ankle -> heel -> toe, flattened (width 0.052 / height 0.032).
# For a forward path, rx is along X (width), ry is mostly Z (height).
foot_R = [
    (Vector((0.12, 0.0, 0.12)), 0.052, 0.032),   # ankle (overlaps leg end)
    (Vector((0.12, -0.02, 0.06)), 0.050, 0.030), # heel
    (Vector((0.12, -0.14, 0.02)), 0.046, 0.026), # toe
]
o_foot_R = build_tube("TAMMY_foot_R", smooth_stations(foot_R))
o_foot_L = build_tube("TAMMY_foot_L", smooth_stations(mirror_x(foot_R)))

for ob in (o_leg_R, o_leg_L, o_foot_R, o_foot_L):
    ob.data.materials.append(mat)
    check_manifold(ob)

# --- measurements ---
print("S05 MEASURE leg hip->ankle %.3f (z 0.82 -> 0.12)" % (0.82 - 0.12), flush=True)
print("S05 MEASURE leg taper thigh 0.115 knee 0.085 calf 0.095 ankle 0.055", flush=True)
print("S05 MEASURE foot length ankle->toe %.3f (y 0.0 -> -0.14)" % 0.14, flush=True)
print("S05 MEASURE leg gap: centres x +/-0.12, r 0.115 -> inner edges at x +/-0.005 (separate)", flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S05 SAVED", DST, flush=True)
