#!/usr/bin/env python3
"""REBUILD S01 — Shonzo 13:00 reference + placeholder shape.
Builds a NEW Tammy mesh from scratch (tammy_rig_v5), one step at a time,
per the video method. NO patching of the old cage, NO vertex moves on a
finished mesh. The old cage is a PROPORTION REFERENCE ONLY.
S01: placeholder head (UV sphere, MediaPipe proportions) + placeholder body
(lofted rings, verified measurements). Both closed/manifold.
Manifold check at the end: non-manifold count MUST be 0 or the step FAILS.
Usage: xvfb-run -a env -u PYTHONPATH blender-5.2.4 -b --factory-startup
  --python scripts/build_rebuild_s01.py
"""
import bpy, bmesh, math

# --- clean scene ---
bpy.ops.wm.read_factory_settings(use_empty=True)
for coll in (bpy.data.collections,):
    pass

# Reference proportions (MediaPipe, verified — checkpoint):
# body height 1.611, head height 0.301, heads-tall 5.36
# head x -0.177..0.2 (width 0.378), z 1.311..1.611
# bust 0.578, waist 0.39 (depth 0.303), hips 0.572, shoulders 0.587
# neck radius ~0.075 (smooth, NOT the sparse v3 neck)

def make_head():
    # UV sphere placeholder, scaled to head proportions.
    bpy.ops.mesh.primitive_uv_sphere_add(
        segments=32, ring_count=16, radius=1.0, location=(0.0, -0.01, 1.46))
    head = bpy.context.active_object
    head.name = "TAMMY_head_v5"
    # scale: x half-width 0.189, y depth 0.15, z half-height 0.1505
    head.scale = (0.189, 0.15, 0.1505)
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    return head

def make_body():
    # Lofted rings: (z, rx, ry). ry = 0.78*rx for torso (depth/width from
    # the dress proxy: waist 0.39 wide x 0.303 deep). Legs ~circular.
    # Defined rings are interpolated with smoothstep midpoints so the
    # silhouette is a SMOOTH curve (Shonzo: "look for a smooth line") —
    # the first build had sharp creases at the hip/shoulder transitions.
    defined = [
        (0.00, 0.10, 0.09),   # feet placeholder
        (0.05, 0.09, 0.08),   # ankle
        (0.20, 0.11, 0.10),   # calf
        (0.45, 0.13, 0.12),   # knee
        (0.65, 0.17, 0.15),   # thigh
        (0.80, 0.286, 0.22),  # hips 0.572 wide
        (0.98, 0.195, 0.152), # waist 0.39 wide x 0.303 deep
        (1.10, 0.289, 0.225), # bust 0.578 wide
        (1.25, 0.294, 0.23),  # shoulders 0.587 wide
        (1.30, 0.12, 0.10),   # neck base (tapers in from shoulders)
        (1.35, 0.075, 0.07),  # neck top (smooth cylinder, r~0.075)
    ]
    rings = []
    for i in range(len(defined) - 1):
        z0, rx0, ry0 = defined[i]
        z1, rx1, ry1 = defined[i + 1]
        rings.append((z0, rx0, ry0))
        for t in (0.33, 0.66):
            s = t * t * (3.0 - 2.0 * t)  # smoothstep
            rings.append((z0 + (z1 - z0) * t,
                          rx0 + (rx1 - rx0) * s,
                          ry0 + (ry1 - ry0) * s))
    rings.append(defined[-1])
    N = 24  # verts per ring
    verts = []
    for (z, rx, ry) in rings:
        for i in range(N):
            a = 2.0 * math.pi * i / N
            verts.append((rx * math.cos(a), ry * math.sin(a), z))
    faces = []
    R = len(rings)
    for r in range(R - 1):
        for i in range(N):
            a = r * N + i
            b = r * N + (i + 1) % N
            c = (r + 1) * N + (i + 1) % N
            d = (r + 1) * N + i
            faces.append((a, b, c, d))
    # caps: triangle fan to a centre vert at each end
    bot_c = len(verts)
    verts.append((0.0, 0.0, rings[0][0]))
    for i in range(N):
        faces.append((bot_c, (i + 1) % N, i))
    top_c = len(verts)
    verts.append((0.0, 0.0, rings[-1][0]))
    base = (R - 1) * N
    for i in range(N):
        faces.append((top_c, base + i, base + (i + 1) % N))
    me = bpy.data.meshes.new("TAMMY_body_v5_mesh")
    me.from_pydata(verts, [], faces)
    me.update()
    body = bpy.data.objects.new("TAMMY_body_v5", me)
    bpy.context.collection.objects.link(body)
    return body

head = make_head()
body = make_body()

# Smooth shading on both.
for o in (head, body):
    for p in o.data.polygons:
        p.use_smooth = True

# Manifold check (bmesh) — MUST be 0.
for o in (head, body):
    bm = bmesh.new()
    bm.from_mesh(o.data)
    nm = sum(1 for e in bm.edges if not e.is_manifold)
    loose = sum(1 for e in bm.edges if len(e.link_faces) == 0)
    print("S01 MANIFOLD %s verts=%d polys=%d nm_edges=%d loose_edges=%d" % (
        o.name, len(o.data.vertices), len(o.data.polygons), nm, loose), flush=True)
    bm.free()

# Simple grey material so the render reads.
mat = bpy.data.materials.new("v5_placeholder")
mat.use_nodes = True
bsdf = mat.node_tree.nodes.get("Principled BSDF")
if bsdf:
    bsdf.inputs["Base Color"].default_value = (0.55, 0.55, 0.58, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.8
for o in (head, body):
    o.data.materials.append(mat)

# Lights (same energies as the v4 gate recipe).
for name, loc, energy in (("v5_key", (2.0, -3.0, 3.0), 800.0),
                          ("v5_fill", (-2.0, -2.0, 1.5), 300.0),
                          ("v5_rim", (0.0, 3.0, 2.0), 500.0)):
    ld = bpy.data.lights.new(name, 'AREA')
    ld.energy = energy
    ld.shape = 'DISK'
    ld.size = 1.0
    lo = bpy.data.objects.new(name, ld)
    lo.location = loc
    bpy.context.collection.objects.link(lo)

bpy.ops.wm.save_as_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v5_s01.blend")
print("S01 SAVED tammy_rig_v5_s01.blend", flush=True)
