#!/usr/bin/env python3
"""Topology audit of TAMMY_body — is this a clean tutorial-quality cage?
Data-only. Counts tris/quads/ngons, poles, non-manifold edges, and
vertex-density distribution. Run: blender -b --factory-startup
--python scripts/audit_topology.py
"""
import bpy, bmesh
from collections import Counter

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
body = bpy.data.objects.get("TAMMY_body")
me = body.data
bm = bmesh.new()
bm.from_mesh(me)
print("MESH:", body.name, "verts:", len(me.vertices), "edges:", len(me.edges), "polys:", len(me.polygons))

# Poly type counts
kinds = Counter(len(p.vertices) for p in me.polygons)
print("POLY SIDES:", dict(sorted(kinds.items())))
tris = kinds.get(3, 0)
quads = kinds.get(4, 0)
ngons = sum(v for k, v in kinds.items() if k > 4)
print("TRIS: %d (%.1f%%)  QUADS: %d (%.1f%%)  NGONS: %d" % (
    tris, 100*tris/len(me.polygons), quads, 100*quads/len(me.polygons), ngons))

# Valence (poles): verts with != 4 linked edges (bmesh)
val = Counter()
for v in bm.verts:
    val[len(v.link_edges)] += 1
print("VERTEX VALENCE:", dict(sorted(val.items())))
poles3 = val.get(3, 0)
poles5p = sum(v for k, v in val.items() if k >= 5)
print("POLES: 3-valence=%d, 5+-valence=%d (of %d verts)" % (poles3, poles5p, len(bm.verts)))

# Non-manifold edges (bmesh)
nm = sum(1 for e in bm.edges if not e.is_manifold)
print("NON-MANIFOLD EDGES:", nm)

# Loose verts / loose edges
loose_v = sum(1 for v in bm.verts if len(v.link_edges) == 0)
loose_e = sum(1 for e in bm.edges if len(e.link_faces) == 0)
print("LOOSE verts:", loose_v, " loose edges:", loose_e)

# Vertex density by region (verts per region) — head vs torso vs limbs
def region_count(name, cond):
    n = sum(1 for v in me.vertices if cond(v.co))
    print("REGION %s verts: %d" % (name, n))
region_count("HEAD z>1.30", lambda c: c.z > 1.30)
region_count("TORSO 0.65<z<1.30", lambda c: 0.65 < c.z <= 1.30)
region_count("LEGS z<0.65", lambda c: c.z <= 0.65)
region_count("ARMS |x|>0.30, z 0.9..1.35", lambda c: abs(c.x) > 0.30 and 0.9 < c.z < 1.35)
# Face region density: eye/mouth loops need verts
region_count("FACE z 1.35..1.55, |x|<0.12", lambda c: 1.35 < c.z < 1.55 and abs(c.x) < 0.12)

# Modifiers on the body (subsurf? smooth? corrective?)
print("MODIFIERS:", [(m.type, m.name) for m in body.modifiers])
# Smooth shading: how many polys are smooth vs flat
smooth = sum(1 for p in me.polygons if p.use_smooth)
print("SMOOTH polys: %d / %d (%.1f%%)" % (smooth, len(me.polygons), 100*smooth/len(me.polygons)))
# Sharp edges marked
sharp = sum(1 for e in me.edges if e.use_edge_sharp)
print("SHARP marked edges:", sharp)
print("AUDIT DONE", flush=True)
