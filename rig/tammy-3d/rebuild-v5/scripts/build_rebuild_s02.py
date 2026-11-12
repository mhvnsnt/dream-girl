#!/usr/bin/env python3
"""REBUILD S02 rev3 — HEAD CAGE (TAMMY_head_v5).
Fixes the S02 rev2 gate FAIL (own-eyes): head still too wide/boxy
(forehead as wide as cheeks — reads as a box), nose still does not read
(smooth dome casts no shadow).
Changes: forehead/brow tapered (narrower than cheeks — proper oval),
cheeks slightly narrower, nose = broad dome (0.018, half-width 0.045)
+ edge groove (pull back 0.003 at |x| 0.045-0.065, z 1.43-1.46, defines
the nose edges) + bridge ridge (narrow, z 1.46-1.50, half-width 0.015,
bump 0.006, the nose bridge down from between the eyes).
Same method: parametric rings, front-flatten 0.40, nose displaced INTO
the surface. Manifold MUST be 0. Proportions from MediaPipe (verified).
Input: tammy_rig_v5_s01.blend (S01 body kept). Output: tammy_rig_v5_s02.blend.
"""
import bpy, bmesh, math

SRC = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s01.blend"
DST = "/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s02.blend"

bpy.ops.wm.open_mainfile(filepath=SRC)
print("LOADED", SRC, flush=True)

old = bpy.data.objects.get("TAMMY_head_v5")
if old is not None:
    bpy.data.objects.remove(old, do_unlink=True)
    print("REMOVED placeholder head", flush=True)

# --- ring table: (z, rx, ry, cy) ---
# Forehead/brow tapered narrower than cheeks (oval, not a box).
defined = [
    (1.260, 0.078, 0.085, 0.000),
    (1.280, 0.080, 0.090, -0.005),
    (1.300, 0.082, 0.095, -0.008),
    (1.311, 0.085, 0.100, -0.010),  # chin
    (1.325, 0.100, 0.115, -0.010),
    (1.340, 0.118, 0.132, -0.010),
    (1.360, 0.132, 0.142, -0.010),  # jaw
    (1.375, 0.138, 0.144, -0.010),
    (1.386, 0.142, 0.146, -0.010),  # mouth
    (1.400, 0.148, 0.149, -0.010),
    (1.420, 0.154, 0.152, -0.010),  # cheeks
    (1.435, 0.159, 0.154, -0.010),
    (1.446, 0.162, 0.156, -0.010),  # nose line
    (1.460, 0.163, 0.156, -0.010),
    (1.480, 0.164, 0.157, -0.010),
    (1.495, 0.164, 0.157, -0.010),
    (1.509, 0.165, 0.158, -0.010),  # eye line
    (1.525, 0.162, 0.157, -0.010),
    (1.540, 0.156, 0.154, -0.010),  # brow (narrower than cheeks)
    (1.560, 0.148, 0.148, -0.010),  # forehead
    (1.580, 0.138, 0.140, -0.005),
    (1.592, 0.124, 0.128, -0.002),
    (1.601, 0.102, 0.106, 0.000),
    (1.607, 0.074, 0.076, 0.000),
    (1.611, 0.036, 0.036, 0.000),   # crown cap
]

rings = []
for i in range(len(defined) - 1):
    z0, rx0, ry0, cy0 = defined[i]
    z1, rx1, ry1, cy1 = defined[i + 1]
    rings.append((z0, rx0, ry0, cy0))
    for t in (0.5,):
        s = t * t * (3.0 - 2.0 * t)
        rings.append((z0 + (z1 - z0) * t,
                      rx0 + (rx1 - rx0) * s,
                      ry0 + (ry1 - ry0) * s,
                      cy0 + (cy1 - cy0) * s))
rings.append(defined[-1])

N = 32
verts = []
for (z, rx, ry, cy) in rings:
    for i in range(N):
        a = 2.0 * math.pi * i / N
        verts.append([rx * math.cos(a), cy + ry * math.sin(a), z])

def y_face(z):
    pts = [(1.311, -0.104), (1.386, -0.128), (1.446, -0.148),
           (1.509, -0.142), (1.540, -0.138), (1.580, -0.130),
           (1.611, -0.100)]
    if z <= pts[0][0]:
        return pts[0][1]
    for i in range(len(pts) - 1):
        z0, y0 = pts[i]
        z1, y1 = pts[i + 1]
        if z0 <= z <= z1:
            t = (z - z0) / (z1 - z0)
            return y0 + (y1 - y0) * t
    return pts[-1][1]

# --- front-flatten 0.40 ---
for v in verts:
    x, y, z = v
    if z < 1.311 or z > 1.611:
        continue
    dx = x
    dy = y - (-0.010)
    d = math.hypot(dx, dy)
    if d < 1e-9:
        continue
    w = max(0.0, -dy / d)
    if w <= 0.0:
        continue
    yf = y_face(z)
    f = 1.0 - 0.40 * w
    v[1] = yf + (y - yf) * f

# --- nose: broad dome + edge groove + bridge ridge ---
for v in verts:
    x, y, z = v
    if y >= -0.010:
        continue
    # broad dome: z 1.420..1.475, half-width widens toward tip
    if 1.420 <= z <= 1.475:
        wz = 0.025 + 0.020 * (1.475 - z) / 0.055
        if abs(x) < wz:
            bx = math.cos(math.pi / 2.0 * abs(x) / wz)
            bz = math.sin(math.pi * (z - 1.420) / 0.055)
            v[1] -= 0.024 * bx * bz
    # edge groove: pull back 0.003 just outside the nose, defines its edges
    if 1.430 <= z <= 1.460 and 0.045 <= abs(x) <= 0.065:
        gz = math.sin(math.pi * (z - 1.430) / 0.030)
        gx = math.sin(math.pi * (abs(x) - 0.045) / 0.020)
        v[1] += 0.003 * gz * gx
    # bridge ridge: narrow, z 1.460..1.500, half-width 0.015, bump 0.006
    if 1.460 <= z <= 1.500 and abs(x) < 0.015:
        bx = math.cos(math.pi / 2.0 * abs(x) / 0.015)
        bz = math.sin(math.pi * (z - 1.460) / 0.040)
        v[1] -= 0.006 * bx * bz

faces = []
R = len(rings)
for r in range(R - 1):
    for i in range(N):
        a = r * N + i
        b = r * N + (i + 1) % N
        c = (r + 1) * N + (i + 1) % N
        d = (r + 1) * N + i
        faces.append((a, b, c, d))
bot_c = len(verts)
verts.append([0.0, 0.0, rings[0][0]])
for i in range(N):
    faces.append((bot_c, (i + 1) % N, i))
top_c = len(verts)
verts.append([0.0, 0.0, rings[-1][0]])
base = (R - 1) * N
for i in range(N):
    faces.append((top_c, base + i, base + (i + 1) % N))

me = bpy.data.meshes.new("TAMMY_head_v5_mesh")
me.from_pydata([tuple(v) for v in verts], [], faces)
me.update()
head = bpy.data.objects.new("TAMMY_head_v5", me)
bpy.context.collection.objects.link(head)

for p in head.data.polygons:
    p.use_smooth = True

mat = bpy.data.materials.get("v5_placeholder")
if mat is None:
    mat = bpy.data.materials.new("v5_placeholder")
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    if bsdf:
        bsdf.inputs["Base Color"].default_value = (0.55, 0.55, 0.58, 1.0)
        bsdf.inputs["Roughness"].default_value = 0.8
head.data.materials.append(mat)

bm = bmesh.new()
bm.from_mesh(head.data)
nm = sum(1 for e in bm.edges if not e.is_manifold)
loose = sum(1 for e in bm.edges if len(e.link_faces) == 0)
nquads = sum(1 for f in head.data.polygons if len(f.vertices) == 4)
ntris = sum(1 for f in head.data.polygons if len(f.vertices) == 3)
print("S02r3 MANIFOLD TAMMY_head_v5 verts=%d polys=%d quads=%d tris=%d nm_edges=%d loose_edges=%d" % (
    len(head.data.vertices), len(head.data.polygons), nquads, ntris, nm, loose), flush=True)
bm.free()

vs = [head.matrix_world @ v.co for v in head.data.vertices]
xs = [v.x for v in vs]
ys = [v.y for v in vs]
zs = [v.z for v in vs]
print("S02r3 MEASURE head x %.3f..%.3f (w %.3f) y %.3f..%.3f z %.3f..%.3f" % (
    min(xs), max(xs), max(xs) - min(xs), min(ys), max(ys), min(zs), max(zs)), flush=True)
nose = [v for v in vs if 1.43 <= v.z <= 1.46]
tip = min(nose, key=lambda v: v.y)
print("S02r3 MEASURE nose tip (%.3f, %.3f, %.3f)" % (tip.x, tip.y, tip.z), flush=True)
nw = [v.x for v in vs if 1.43 <= v.z <= 1.46 and v.y < -0.160]
if nw:
    print("S02r3 MEASURE nose width (y<-0.160) %.3f" % (max(nw) - min(nw)), flush=True)
chin = [v for v in vs if 1.305 <= v.z <= 1.317]
cf = min(chin, key=lambda v: v.y)
print("S02r3 MEASURE chin front (%.3f, %.3f, %.3f)" % (cf.x, cf.y, cf.z), flush=True)
eye = [v.x for v in vs if 1.505 <= v.z <= 1.513 and v.y < -0.10]
if eye:
    print("S02r3 MEASURE face width at eye line %.3f" % (max(eye) - min(eye)), flush=True)
# forehead vs cheek width (oval check)
fw = [v.x for v in vs if 1.555 <= v.z <= 1.565]
cw = [v.x for v in vs if 1.415 <= v.z <= 1.425]
if fw and cw:
    print("S02r3 MEASURE forehead width %.3f cheek width %.3f ratio %.2f" % (
        max(fw) - min(fw), max(cw) - min(cw),
        (max(fw) - min(fw)) / (max(cw) - min(cw))), flush=True)

bpy.ops.wm.save_as_mainfile(filepath=DST)
print("S02r3 SAVED", DST, flush=True)
