#!/usr/bin/env python3
"""Inspect DATA_TRANSFER custom normals + non-manifold edge locations.
Data-only. Run: blender -b --factory-startup --python scripts/inspect_normals_nm.py
"""
import bpy, bmesh
from collections import Counter

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
body = bpy.data.objects.get("TAMMY_body")
me = body.data

# --- DATA_TRANSFER modifier ---
for m in body.modifiers:
    if m.type == 'DATA_TRANSFER':
        print("DT %s: object=%s mix_mode=%s" % (
            m.name, m.object.name if m.object else None, m.mix_mode))
        print("DT layers: vert_data=%s edge_data=%s loop_data=%s poly_data=%s" % (
            m.use_vert_data, m.use_edge_data, m.use_loop_data, m.use_poly_data))
        print("DT mapping: vert=%s loop=%s poly=%s" % (
            m.vert_mapping, m.loop_mapping, m.poly_mapping))
        if m.object:
            src = m.object
            print("DT SOURCE: %s type=%s (same object? %s)" % (
                src.name, src.type, src is body))

# --- Custom normals: are they present? Do they match face normals? ---
print("HAS CUSTOM NORMALS:", me.has_custom_normals)
if me.has_custom_normals:
    # Compare custom loop normals vs computed face normals on a sample of face loops
    me.calc_normals_split()
    import math
    diffs = []
    for loop in me.loops[:2000]:
        cn = loop.normal
        fn = me.polygons[loop.polygon_index].normal
        d = cn.x*fn.x + cn.y*fn.y + cn.z*fn.z  # dot product; 1.0 = aligned
        diffs.append(d)
    diffs.sort()
    print("CUSTOM vs FACE normal dot: min=%.3f p10=%.3f median=%.3f" % (
        diffs[0], diffs[len(diffs)//10], diffs[len(diffs)//2]))
    print("(dot < 0.9 means custom normals diverge strongly from geometry)")

# --- Non-manifold edges: where are they? ---
bm = bmesh.new()
bm.from_mesh(me)
nm = [e for e in bm.edges if not e.is_manifold]
print("NON-MANIFOLD EDGES:", len(nm))
zs = Counter()
for e in nm:
    z = round((e.verts[0].co.z + e.verts[1].co.z) / 2, 1)
    zs[z] += 1
print("NM BY Z-BAND:", dict(sorted(zs.items())))
# Sample a few NM edge locations
for e in nm[:10]:
    a, b = e.verts[0].co, e.verts[1].co
    print("NM EDGE at (%.3f,%.3f,%.3f)-(%.3f,%.3f,%.3f) faces=%d" % (
        a.x, a.y, a.z, b.x, b.y, b.z, len(e.link_faces)))
print("INSPECT DONE", flush=True)
