#!/usr/bin/env python3
"""Map the boundary loops of TAMMY_body: trace each open loop (boundary edges
with exactly 1 face) into its vertex sequence and report its extent.
Data-only. Run: blender -b --factory-startup --python scripts/map_boundary_loops.py
"""
import bpy, bmesh
from collections import defaultdict

bpy.ops.wm.open_mainfile(filepath="/home/hatch/workspace/_tammy-rig-v4-fix-20261112/tammy_rig_v4_fix.blend")
body = bpy.data.objects.get("TAMMY_body")
me = body.data
bm = bmesh.new()
bm.from_mesh(me)
bm.verts.ensure_lookup_table()
bm.edges.ensure_lookup_table()

# Boundary edges: exactly 1 linked face.
bnd = [e for e in bm.edges if len(e.link_faces) == 1]
print("BOUNDARY EDGES:", len(bnd))
# Build adjacency: vert -> boundary neighbor verts
adj = defaultdict(set)
for e in bnd:
    a, b = e.verts[0].index, e.verts[1].index
    adj[a].add(b)
    adj[b].add(a)
# Trace loops
visited = set()
loops = []
for start in list(adj.keys()):
    if start in visited:
        continue
    # Walk the loop
    loop = [start]
    visited.add(start)
    prev, cur = None, start
    while True:
        nbrs = [n for n in adj[cur] if n != prev]
        nxt = None
        for n in nbrs:
            if n not in visited:
                nxt = n
                break
        if nxt is None:
            break
        loop.append(nxt)
        visited.add(nxt)
        prev, cur = cur, nxt
    loops.append(loop)
print("LOOPS FOUND:", len(loops))
for i, loop in enumerate(sorted(loops, key=len, reverse=True)):
    vs = [bm.verts[j].co for j in loop]
    xs = [c.x for c in vs]; ys = [c.y for c in vs]; zs = [c.z for c in vs]
    closed = loop[0] in adj[loop[-1]] if loop else False
    print("LOOP %d: n=%d closed=%s x[%.3f,%.3f] y[%.3f,%.3f] z[%.3f,%.3f]" % (
        i, len(loop), closed, min(xs), max(xs), min(ys), max(ys), min(zs), max(zs)))
    # Center of the loop
    cx = sum(xs)/len(xs); cy = sum(ys)/len(ys); cz = sum(zs)/len(zs)
    print("   center=(%.3f, %.3f, %.3f)" % (cx, cy, cz))
# Multi-face edges (3+ faces): where?
multi = [e for e in bm.edges if len(e.link_faces) >= 3]
print("MULTI-FACE (3+) EDGES:", len(multi))
if multi:
    zs = [round((e.verts[0].co.z + e.verts[1].co.z)/2, 2) for e in multi]
    from collections import Counter
    print("MULTI BY Z:", dict(sorted(Counter(zs).items())))
    for e in multi[:5]:
        c = (e.verts[0].co + e.verts[1].co) / 2
        print("MULTI at (%.3f, %.3f, %.3f) faces=%d" % (c.x, c.y, c.z, len(e.link_faces)))
bm.free()
print("MAP DONE", flush=True)
